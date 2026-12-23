import { NextResponse } from "next/server";
import bcrypt from "bcryptjs";
import { getAuthUser, saveAuthUser } from "@/lib/auth-store";
import { databaseError, isDatabaseError } from "@/lib/api-response";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function POST(request: Request) {
  try {
    let body: Record<string, unknown>;
    try {
      body = (await request.json()) as Record<string, unknown>;
    } catch {
      return NextResponse.json({ success: false, message: "Invalid request payload." }, { status: 400 });
    }

    const email = typeof body.email === "string" ? body.email.trim().toLowerCase() : "";
    const password = typeof body.password === "string" ? body.password : "";

    if (!/^\S+@\S+\.\S+$/.test(email) || password.length < 6) {
      return NextResponse.json(
        { success: false, message: "Enter a valid email and a password of at least 6 characters." },
        { status: 400 }
      );
    }

    const user = await getAuthUser(email);
    if (!user) {
      return NextResponse.json({ success: false, message: "Account not found." }, { status: 404 });
    }

    await saveAuthUser({
      id: user.id,
      name: user.name,
      email,
      password: await bcrypt.hash(password, 10),
      emailVerified: true,
    });

    return NextResponse.json({ success: true, message: "Password updated successfully. You can now sign in." });
  } catch (error) {
    if (isDatabaseError(error)) return databaseError(error);
    console.error("PASSWORD RESET ERROR", error);
    return NextResponse.json(
      { success: false, message: "Unable to reset your password. Please try again shortly." },
      { status: 500 }
    );
  }
}
