# data.py — ALL portfolio content lives here.
# RULE: only PUBLISHED projects are shown on the site (Joshua's rule, 2026-12-02).
# A project counts as published only when it is live with a REAL demo_url.
# Unpublished projects stay in this file with "published": False — flip it to
# True and add the real demo_url when that project goes live. Never put a fake link.
# To add a project: copy one dict, change the values, give it a unique slug.
# demo_url / github_url: leave as None until you have a REAL link.

PROJECTS = [
    {
        "slug": "asan-si-maam",
        "title": "ASAN SI MAAM",
        "category": "System",
        "description": "Teacher consultation and booking system for VSU Alangalang. Students check if Ma'am or Sir is available before going to the faculty and book a consultation — no more wasted trips. Used by real teachers.",
        "tech": ["Python", "Flask", "SQLite", "HTML", "CSS", "JavaScript"],
        "status": "Live",
        "published": True,
        "gradient": "linear-gradient(135deg, #17321A, #2E7D32)",
        "demo_url": "https://castinojoshua.pythonanywhere.com",
        "github_url": "https://github.com/castinojoshua588-eng/asan-si-maam",
    },
    {
        "slug": "lets-code",
        "title": "Let's Code",
        "category": "System",
        "description": "Programming test quiz game — students answer coding questions in Python, C, C++, Java, HTML, CSS, and JavaScript against the clock, with auto-checking, scores, and a separate leaderboard per difficulty. Admin manages the question bank.",
        "tech": ["Python", "Flask", "SQLite", "HTML", "CSS", "JavaScript"],
        "status": "Live",
        "published": True,
        "gradient": "linear-gradient(135deg, #0B1526, #2563EB)",
        "demo_url": "https://castinojoshua.pythonanywhere.com/lets-code",
        "github_url": "https://github.com/castinojoshua588-eng/lets-code",
    },
    {
        "slug": "eduai-leyte",
        "title": "EduAI Leyte",
        "category": "AI",
        "description": "AI-powered educational platform designed to help students access educational assistance.",
        "tech": ["Python", "Flask", "SQLite", "Gemini API"],
        "status": "In Development",
        "published": False,
        "gradient": "linear-gradient(135deg, #3B82F6, #1D4ED8)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "tubiggo",
        "title": "tubigGo",
        "category": "Web",
        "description": "Water station locator platform helping residents find nearby water stations.",
        "tech": ["Python", "Flask", "HTML", "CSS", "JavaScript"],
        "status": "Proposal",
        "published": False,
        "gradient": "linear-gradient(135deg, #2563EB, #1E40AF)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "pet-boarding-hotel",
        "title": "Pet Boarding Hotel System",
        "category": "System",
        "description": "Python OOP management system for pet owners, pets, rooms, bookings, and boarding services.",
        "tech": ["Python", "OOP", "SQLite"],
        "status": "Completed",
        "published": False,
        "gradient": "linear-gradient(135deg, #60A5FA, #1E3A8A)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "vsu-bus-reservation",
        "title": "VSU Bus Reservation System",
        "category": "Web",
        "description": "Bus ticket reservation platform with student login, admin dashboard, seat selection, and ticket management.",
        "tech": ["Python", "Flask", "MySQL"],
        "status": "Proposal",
        "published": False,
        "gradient": "linear-gradient(135deg, #818CF8, #3730A3)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "qr-attendance",
        "title": "QR Attendance System",
        "category": "System",
        "description": "Digital attendance monitoring system using QR codes.",
        "tech": ["Python", "Flask", "SQLite"],
        "status": "Proposal",
        "published": False,
        "gradient": "linear-gradient(135deg, #22D3EE, #0E7490)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "school-clinic",
        "title": "School Clinic Management System",
        "category": "System",
        "description": "System for managing student clinic records and clinic activities.",
        "tech": ["Python", "Flask", "MySQL"],
        "status": "Proposal",
        "published": False,
        "gradient": "linear-gradient(135deg, #3B82F6, #172554)",
        "demo_url": None,
        "github_url": None,
    },
    {
        "slug": "inventory-management",
        "title": "Inventory Management System",
        "category": "System",
        "description": "System for managing products, stock, and inventory transactions.",
        "tech": ["Python", "Flask", "SQLite"],
        "status": "Proposal",
        "published": False,
        "gradient": "linear-gradient(135deg, #93C5FD, #1D4ED8)",
        "demo_url": None,
        "github_url": None,
    },
]

TECH_STACK = [
    ("Python", "#3776AB"), ("PHP", "#777BB3"), ("Java", "#E76F00"),
    ("HTML", "#E34F26"), ("CSS", "#1572B6"), ("JavaScript", "#38BDF8"),
    ("MySQL", "#00758F"), ("Flask", "#60A5FA"), ("Laravel", "#FF2D20"),
    ("Git", "#F05032"), ("GitHub", "#E6EDF3"), ("VS Code", "#007ACC"),
]

SKILLS = [
    ("Programming", [("Python", 85), ("Java", 70), ("PHP", 65), ("C", 70)]),
    ("Frontend Development", [("HTML", 90), ("CSS", 85), ("JavaScript", 75)]),
    ("Backend Development", [("Flask", 80), ("Laravel", 60), ("REST APIs", 70)]),
    ("Database Management", [("MySQL", 75), ("SQLite", 85)]),
    ("Software Development", [("OOP", 85), ("System Design", 70), ("Debugging", 80)]),
    ("UI/UX Design", [("Responsive Design", 80), ("Figma", 65), ("Wireframing", 70)]),
]

# Achievements: ONLY verified items. Do not add wins/certificates you do not have.
ACHIEVEMENTS = [
    {
        "title": "IT Month 2026 — Hufflepuff (Badgers)",
        "detail": "House member of Hufflepuff (Badgers) at VSU Alangalang for IT Month 2026.",
        "tag": "IT Month 2026",
        "placeholder": False,
    },
    {
        "title": "EduAI Leyte — Flask System Built",
        "detail": "Built an AI-powered educational platform in Flask with student login.",
        "tag": "Project",
        "placeholder": False,
    },
    {
        "title": "Quiz System — Flask App Built",
        "detail": "Built a quiz system in Flask: 10 IT questions, instant score with review, question management, top scores.",
        "tag": "Project",
        "placeholder": False,
    },
    {
        "title": "Module 4 — Student Performance Monitoring System (C)",
        "detail": "Menu-driven C program using 1D and 2D arrays and user-defined functions for 5 students and 4 subjects.",
        "tag": "School Project",
        "placeholder": False,
    },
]

# Gallery: his real photo only — placeholders removed at his request.
GALLERY = [
    {"src": "images/profile.jpg", "caption": "IT Month 2026 — Hufflepuff (Badgers), VSU Alangalang", "placeholder": False},
]
