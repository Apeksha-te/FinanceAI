import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("Project_Report/diagrams", exist_ok=True)

def get_font(size, bold=False):
    # Try standard Windows Arial or fallback to default
    try:
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
        return ImageFont.truetype(font_path, size)
    except:
        return ImageFont.load_default()

def draw_architecture_diagram():
    w, h = 1000, 700
    img = Image.new("RGB", (w, h), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    title_font = get_font(20, True)
    header_font = get_font(15, True)
    body_font = get_font(12, False)

    # Title
    draw.text((w/2, 25), "FINANCEAI SYSTEM ARCHITECTURE", fill="#0F172A", font=title_font, anchor="mm")

    # Layer 1: Client Layer
    draw.rounded_rectangle([60, 60, 940, 160], radius=12, fill="#EFF6FF", outline="#3B82F6", width=2)
    draw.text((80, 75), "1. PRESENTATION LAYER (CLIENT / BROWSER)", fill="#1E40AF", font=header_font)
    
    clients = [
        ("Dashboard & Charts (Recharts)", 80, 105, 330, 145),
        ("Tax Assistant (Reactive UI)", 350, 105, 600, 145),
        ("Expense & Loan Manager", 620, 105, 770, 145),
        ("AI Chatbot View", 790, 105, 920, 145)
    ]
    for text, x1, y1, x2, y2 in clients:
        draw.rounded_rectangle([x1, y1, x2, y2], radius=6, fill="#FFFFFF", outline="#93C5FD", width=1)
        draw.text(((x1+x2)/2, (y1+y2)/2), text, fill="#1E3A8A", font=body_font, anchor="mm")

    # Arrow Down
    draw.line([(500, 160), (500, 190)], fill="#64748B", width=3)
    draw.polygon([(495, 185), (505, 185), (500, 195)], fill="#64748B")
    draw.text((515, 175), "HTTP / JSON REST & Server Actions", fill="#475569", font=body_font)

    # Layer 2: Next.js Full Stack Backend Layer
    draw.rounded_rectangle([60, 200, 940, 410], radius=12, fill="#F0FDF4", outline="#10B981", width=2)
    draw.text((80, 215), "2. APPLICATION & COMPUTATION LAYER (NEXT.JS 16 APP ROUTER)", fill="#065F46", font=header_font)

    apps = [
        ("Auth Controller & JWT\n/api/auth/*", 80, 250, 250, 310),
        ("Financial Cashflow & Analytics\n/api/expenses/*, /api/dashboard/*", 270, 250, 520, 310),
        ("Indian Tax Calculation Engine\nOld vs New Slabs, HRA, 80C, 87A", 540, 250, 750, 310),
        ("Gemini AI Middleware\n/api/ai/chat Context Injector", 770, 250, 920, 310),
        ("Loan Affordability & EMI Engine\nlib/finance/loan-calculator", 80, 330, 330, 390),
        ("PDF Report Generator\njspdf + autotable Vector Builder", 350, 330, 620, 390),
        ("Email OTP Verification Engine\nNodemailer Gmail SMTP Transport", 640, 330, 920, 390)
    ]
    for text, x1, y1, x2, y2 in apps:
        draw.rounded_rectangle([x1, y1, x2, y2], radius=6, fill="#FFFFFF", outline="#A7F3D0", width=1)
        draw.text(((x1+x2)/2, (y1+y2)/2), text, fill="#064E3B", font=body_font, anchor="mm", align="center")

    # Arrow Down
    draw.line([(300, 410), (300, 440)], fill="#64748B", width=3)
    draw.polygon([(295, 435), (305, 435), (300, 445)], fill="#64748B")

    draw.line([(700, 410), (700, 440)], fill="#64748B", width=3)
    draw.polygon([(695, 435), (705, 435), (700, 445)], fill="#64748B")

    # Layer 3: Persistence & External Cloud Layer
    draw.rounded_rectangle([60, 450, 500, 660], radius=12, fill="#FAF5FF", outline="#A855F7", width=2)
    draw.text((80, 465), "3A. DATABASE LAYER (MYSQL 8.4)", fill="#6B21A8", font=header_font)
    
    db_tables = [
        ("users (Auth & Passwords)", 80, 500, 270, 540),
        ("pending_registrations", 290, 500, 480, 540),
        ("otp_verifications", 80, 555, 270, 595),
        ("expenses & transactions", 290, 555, 480, 595),
        ("financial_profiles & loans", 80, 610, 480, 650)
    ]
    for text, x1, y1, x2, y2 in db_tables:
        draw.rounded_rectangle([x1, y1, x2, y2], radius=6, fill="#FFFFFF", outline="#E9D5FF", width=1)
        draw.text(((x1+x2)/2, (y1+y2)/2), text, fill="#581C87", font=body_font, anchor="mm")

    # Layer 3B: External Services
    draw.rounded_rectangle([520, 450, 940, 660], radius=12, fill="#FFFBEB", outline="#F59E0B", width=2)
    draw.text((540, 465), "3B. EXTERNAL CLOUD SERVICES", fill="#92400E", font=header_font)

    ext = [
        ("Google Gemini AI API\n(@google/genai, Model: gemini-1.5-flash-latest)", 540, 510, 920, 570),
        ("Google Gmail SMTP Gateway\n(TLS Port 465 Secure OTP Dispatch)", 540, 590, 920, 650)
    ]
    for text, x1, y1, x2, y2 in ext:
        draw.rounded_rectangle([x1, y1, x2, y2], radius=6, fill="#FFFFFF", outline="#FDE68A", width=1)
        draw.text(((x1+x2)/2, (y1+y2)/2), text, fill="#78350F", font=body_font, anchor="mm", align="center")

    img.save("Project_Report/diagrams/architecture_diagram.png")
    print("Saved architecture_diagram.png")

def draw_usecase_diagram():
    w, h = 900, 650
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    title_font = get_font(18, True)
    header_font = get_font(13, True)
    body_font = get_font(11, False)

    # Title
    draw.text((w/2, 25), "FINANCEAI SYSTEM USE CASE DIAGRAM", fill="#0F172A", font=title_font, anchor="mm")

    # Boundaries
    draw.rectangle([220, 60, 680, 620], outline="#2563EB", width=2)
    draw.text((240, 75), "FinanceAI Platform Boundary", fill="#1D4ED8", font=header_font)

    # Actor: User
    draw.ellipse([70, 240, 110, 280], outline="#1E293B", width=2) # head
    draw.line([(90, 280), (90, 350)], fill="#1E293B", width=2) # body
    draw.line([(60, 310), (120, 310)], fill="#1E293B", width=2) # arms
    draw.line([(90, 350), (65, 410)], fill="#1E293B", width=2) # leg L
    draw.line([(90, 350), (115, 410)], fill="#1E293B", width=2) # leg R
    draw.text((90, 425), "Registered User", fill="#0F172A", font=header_font, anchor="mm")

    # Actor: Google Gemini AI
    draw.rectangle([720, 200, 860, 260], fill="#FEF3C7", outline="#D97706", width=2)
    draw.text((790, 230), "<<External Service>>\nGoogle Gemini AI", fill="#92400E", font=body_font, anchor="mm", align="center")

    # Actor: Gmail SMTP
    draw.rectangle([720, 360, 860, 420], fill="#FEF3C7", outline="#D97706", width=2)
    draw.text((790, 390), "<<External Service>>\nGmail SMTP Server", fill="#92400E", font=body_font, anchor="mm", align="center")

    # Use Cases
    use_cases = [
        ("Register & Verify Email (OTP)", 115),
        ("Authenticate / Login (JWT Session)", 175),
        ("View Cash Flow & Dashboard Analytics", 235),
        ("Log & Categorize Daily Expenses", 295),
        ("Calculate Tax (Old vs New Regime)", 355),
        ("Examine HRA & 80C Deductions", 415),
        ("Evaluate Loan Eligibility & EMI", 475),
        ("Query AI Financial Advisor (Gemini)", 535),
        ("Download PDF Financial Report", 590),
    ]

    for uc_text, y in use_cases:
        draw.ellipse([300, y-22, 600, y+22], fill="#F1F5F9", outline="#0284C7", width=1)
        draw.text((450, y), uc_text, fill="#0F172A", font=body_font, anchor="mm")
        # Line from User
        draw.line([(125, 330), (300, y)], fill="#94A3B8", width=1)

    # Connections to external services
    draw.line([(600, 115), (720, 380)], fill="#D97706", width=1) # OTP
    draw.line([(600, 535), (720, 230)], fill="#D97706", width=1) # Gemini

    img.save("Project_Report/diagrams/usecase_diagram.png")
    print("Saved usecase_diagram.png")

def draw_dfd_diagram():
    w, h = 900, 600
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    title_font = get_font(18, True)
    header_font = get_font(13, True)
    body_font = get_font(11, False)

    draw.text((w/2, 25), "FINANCEAI DATA FLOW DIAGRAM (LEVEL 1 DFD)", fill="#0F172A", font=title_font, anchor="mm")

    # Entity: User
    draw.rectangle([40, 240, 160, 310], fill="#E0F2FE", outline="#0369A1", width=2)
    draw.text((100, 275), "User", fill="#0369A1", font=header_font, anchor="mm")

    # Processes
    procs = [
        ("1.0\nUser Auth & Verification", 250, 100),
        ("2.0\nExpense & Cashflow Logging", 250, 230),
        ("3.0\nTax Regime Computation", 250, 360),
        ("4.0\nLoan EMI & Credit Scoring", 250, 490),
        ("5.0\nAI Context Advisory", 550, 230),
        ("6.0\nPDF Vector Reporting", 550, 400),
    ]

    for p_text, x, y in procs:
        draw.ellipse([x, y, x+170, y+70], fill="#F0FDF4", outline="#15803D", width=2)
        draw.text((x+85, y+35), p_text, fill="#14532D", font=body_font, anchor="mm", align="center")

    # Data Store: MySQL Database
    draw.line([(780, 200), (880, 200)], fill="#7E22CE", width=2)
    draw.line([(780, 400), (880, 400)], fill="#7E22CE", width=2)
    draw.text((830, 300), "D1: MySQL DB\n(users, expenses,\ntax, profiles)", fill="#581C87", font=header_font, anchor="mm", align="center")

    # Connecting Arrows
    draw.line([(160, 260), (250, 140)], fill="#475569", width=2)
    draw.line([(160, 275), (250, 265)], fill="#475569", width=2)
    draw.line([(160, 285), (250, 395)], fill="#475569", width=2)
    draw.line([(160, 300), (250, 525)], fill="#475569", width=2)

    # Processes to DB
    draw.line([(420, 135), (780, 250)], fill="#7E22CE", width=1)
    draw.line([(420, 265), (780, 300)], fill="#7E22CE", width=1)
    draw.line([(420, 395), (780, 340)], fill="#7E22CE", width=1)
    draw.line([(420, 265), (550, 265)], fill="#15803D", width=1)
    draw.line([(420, 395), (550, 435)], fill="#15803D", width=1)

    img.save("Project_Report/diagrams/dfd_diagram.png")
    print("Saved dfd_diagram.png")

def draw_er_diagram():
    w, h = 950, 650
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    title_font = get_font(18, True)
    header_font = get_font(12, True)
    body_font = get_font(10, False)

    draw.text((w/2, 25), "FINANCEAI ENTITY-RELATIONSHIP (ER) DIAGRAM", fill="#0F172A", font=title_font, anchor="mm")

    # Tables
    tables = [
        ("users", 50, 80, 260, 240, [
            "PK id: VARCHAR(36)",
            "name: VARCHAR(191)",
            "email: VARCHAR(320) [UQ]",
            "password_hash: VARCHAR(255)",
            "email_verified: BOOLEAN",
            "created_at: TIMESTAMP",
            "updated_at: TIMESTAMP"
        ]),
        ("pending_registrations", 350, 80, 560, 220, [
            "PK email: VARCHAR(320)",
            "name: VARCHAR(191)",
            "password_hash: VARCHAR(255)",
            "expires_at: DATETIME(6)",
            "created_at: TIMESTAMP"
        ]),
        ("otp_verifications", 650, 80, 880, 220, [
            "PK email: VARCHAR(320)",
            "PK purpose: VARCHAR(64)",
            "otp_code: CHAR(6)",
            "expires_at: DATETIME(6)",
            "created_at: TIMESTAMP"
        ]),
        ("expenses", 50, 330, 270, 550, [
            "PK id: VARCHAR(36)",
            "FK user_id: VARCHAR(36)",
            "amount: DECIMAL(12,2)",
            "category: VARCHAR(64)",
            "description: VARCHAR(255)",
            "date: DATE",
            "payment_method: VARCHAR(32)",
            "notes: TEXT",
            "created_at: TIMESTAMP"
        ]),
        ("financial_profiles", 350, 330, 580, 550, [
            "PK id: INT AUTO_INCREMENT",
            "FK user_id: VARCHAR(36)",
            "profession: VARCHAR(64)",
            "income_type: VARCHAR(32)",
            "annual_income: DECIMAL(12,2)",
            "age: INT",
            "tax_regime: VARCHAR(10)",
            "deductions: DECIMAL(12,2)",
            "updated_at: TIMESTAMP"
        ]),
        ("loans", 660, 330, 890, 530, [
            "PK id: VARCHAR(36)",
            "FK user_id: VARCHAR(36)",
            "loan_type: VARCHAR(32)",
            "loan_amount: DECIMAL(12,2)",
            "monthly_emi: DECIMAL(10,2)",
            "approval_status: VARCHAR(32)",
            "created_at: TIMESTAMP"
        ])
    ]

    for name, x1, y1, x2, y2, cols in tables:
        # Table Header
        draw.rectangle([x1, y1, x2, y1+25], fill="#1E40AF", outline="#1E40AF")
        draw.text(((x1+x2)/2, y1+12), name.upper(), fill="#FFFFFF", font=header_font, anchor="mm")
        # Table Body
        draw.rectangle([x1, y1+25, x2, y2], fill="#F8FAFC", outline="#94A3B8")
        cy = y1 + 32
        for col in cols:
            draw.text((x1+10, cy), col, fill="#334155", font=body_font)
            cy += 18

    # Relationships Lines
    # users -> expenses (1 to M)
    draw.line([(155, 240), (155, 330)], fill="#2563EB", width=2)
    draw.text((165, 280), "1:M", fill="#1E40AF", font=body_font)

    # users -> financial_profiles (1 to 1)
    draw.line([(260, 160), (350, 420)], fill="#2563EB", width=2)
    draw.text((310, 280), "1:1", fill="#1E40AF", font=body_font)

    # users -> loans (1 to M)
    draw.line([(260, 200), (660, 430)], fill="#2563EB", width=2)
    draw.text((450, 310), "1:M", fill="#1E40AF", font=body_font)

    img.save("Project_Report/diagrams/er_diagram.png")
    print("Saved er_diagram.png")

if __name__ == "__main__":
    draw_architecture_diagram()
    draw_usecase_diagram()
    draw_dfd_diagram()
    draw_er_diagram()
    print("All diagrams generated successfully.")

