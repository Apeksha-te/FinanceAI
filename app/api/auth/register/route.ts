import { NextResponse } from "next/server";
import bcrypt from "bcryptjs";
import { getAuthUser, publicAuthUser, saveAuthUser } from "@/lib/auth-store";
import { databaseError, isDatabaseError } from "@/lib/api-response";
import { createSession } from "@/lib/server-auth";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

function isValidEmail(email: string) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && !/[\u0000-\u001F\u007F]/.test(email);
}

export async function POST(request: Request) {
  try {
    const rawBody = await request.text();
    let body: Record<string, unknown> = {};
    if (rawBody) {
      try {
        body = JSON.parse(rawBody) as Record<string, unknown>;
      } catch {
        return NextResponse.json({ success: false, message: "Invalid request payload." }, { status: 400 });
      }
    }

    const name = typeof body.name === "string" ? body.name.trim() : "";
    const email = typeof body.email === "string" ? body.email.trim().toLowerCase() : "";
    const password = typeof body.password === "string" ? body.password : "";

    if (!name || !isValidEmail(email) || password.length < 6) {
      return NextResponse.json(
        { success: false, message: "Enter a valid name, email, and password of at least 6 characters." },
        { status: 400 }
      );
    }

    const existing = await getAuthUser(email);
    if (existing) {
      return NextResponse.json(
        { success: false, message: "An account with this email already exists. Please sign in." },
        { status: 409 }
      );
    }

    const passwordHash = await bcrypt.hash(password, 10);
    const user = await saveAuthUser({
      name,
      email,
      password: passwordHash,
      emailVerified: true,
    });

    await createSession({ userId: user.id, email: user.email });
    return NextResponse.json({ success: true, user: publicAuthUser(user) });
  } catch (error) {
    if (isDatabaseError(error)) return databaseError(error);
    console.error("[REGISTER] request failed", error instanceof Error ? error.message : "Unknown error");
    return NextResponse.json(
      { success: false, message: "Unable to create your account. Please try again." },
      { status: 500 }
    );
  }
}
