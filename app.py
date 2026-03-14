"""Samridh S Shetty v4 — Flask backend (real resume data)"""
from flask import Flask, render_template, jsonify, request
from datetime import datetime

app = Flask(__name__, static_folder="static", template_folder="templates")

# ── Real projects from resume ─────────────────────────────────────────────────
PROJECTS = [
    {
        "name":    "Placement Portal with AI",
        "tagline": "Full-stack AI platform · HackXpo S04 winner",
        "year":    "2025",
        "status":  "winner",
        "desc": (
            "Full-stack web platform helping students prepare smarter for placements "
            "through AI-driven insights and real-time analytics. Won 1st place at NMAMIT's "
            "flagship internal hackathon HackXpo S04 for first-year students. Features "
            "AI-based profile analysis and personalised preparation roadmaps via Google "
            "Gemini API, alumni connect, and a placement trends dashboard."
        ),
        "tech":   ["Python", "Flask", "Google Gemini API", "Firebase", "Supabase", "HTML/CSS/JS"],
        "github": "https://github.com/samxshetty",
        "link":   None,
        "annot":  "← won 1st place 🏆",
    },
    {
        "name":    "Docure — Deepfake Detection Tool",
        "tagline": "Document authenticity verification · ML + CV",
        "year":    "2025",
        "status":  "shipped",
        "desc": (
            "Web tool to verify document authenticity by detecting deepfake signatures "
            "and AI-generated text. Implemented signature verification using ORB feature "
            "extraction and Brute-Force Matching, and AI text classification with "
            "scikit-learn and spaCy NLP to distinguish human vs AI content. Added "
            "secure user authentication via Flask."
        ),
        "tech":   ["Python", "Flask", "scikit-learn", "OpenCV", "spaCy", "NLP", "Image Processing"],
        "github": "https://github.com/samxshetty",
        "link":   None,
        "annot":  None,
    },
]

# ── Experience from resume ────────────────────────────────────────────────────
EXPERIENCE = [
    {
        "period":  "Sep 2025 — Present",
        "role":    "Member — Finite Loop Club",
        "org":     "NMAM Institute of Technology",
        "type":    "Club",
        "detail":  None,
        "bullets": [
            "Winner of HackXpo S04 — First Years Hackathon (1st place).",
            "Completed Git & GitHub Essentials Workshop — improved code quality and version control on personal projects.",
            "Completed end-to-end DevOps workshop: containerised a PERN stack app with Docker, configured GitHub Actions CI/CD, deployed via a self-hosted runner.",
        ],
        "annot":   None,
    },
    {
        "period":  "Upcoming — April 2025",
        "role":    "Crew Member — Hackfest S03",
        "org":     "NMAM Institute of Technology",
        "type":    "Organiser",
        "detail":  "Part of the organising crew for Hackfest, a 36-hour national-level hackathon featuring a ₹4,00,000+ prize pool, tech conference talks, and interactive activities for college students across India.",
        "bullets": None,
        "annot":   "← giving back",
    },
    {
        "period":  "Sep 2025 — Jan 2026",
        "role":    "Student Intern",
        "org":     "AIC NITTE Incubation Centre",
        "type":    "Internship",
        "detail":  "Learnt and worked using Python, Figma, Miro, Tinkercad, and Google Colab for ML projects.",
        "bullets": None,
        "annot":   "← first industry exposure",
    },
]

# ── Certifications from resume ────────────────────────────────────────────────
CERTS = [
    {
        "year":    "2024",
        "name":    "Intro to Machine Learning",
        "issuer":  "Craw Security · Techfest IIT Bombay",
        "note":    "Led by Shivam Bamania. Covered full ML pipeline: data preprocessing, Linear Regression, Decision Trees, Random Forests, Boosting, bias-variance tradeoff, and model evaluation.",
    },
    {
        "year":    "2024",
        "name":    "Technology Job Simulation",
        "issuer":  "Deloitte Australia",
        "note":    "Completed a job simulation involving development and coding with Python. Wrote a proposal for creating a data dashboard.",
    },
    {
        "year":    "2025",
        "name":    "Microsoft AI Learning Challenge",
        "issuer":  "Microsoft · AINNOVATION 2025",
        "note":    "Covered AI, ML, Generative AI, NLP, Speech, Computer Vision, and Responsible AI practices.",
    },
]

# ── Stats ─────────────────────────────────────────────────────────────────────
STATS = [
    {"display": "2+",  "label": "PROJECTS BUILT",    "note": "and counting",        "countup": True,  "value": 2,   "suffix": "+"},
    {"display": "1st", "label": "HACKATHON WIN",      "note": "HackXpo S04",         "countup": False, "value": 0,   "suffix": ""},
    {"display": "3+",  "label": "CERTIFICATIONS",     "note": "always learning more","countup": True,  "value": 3,   "suffix": "+"},
    {"display": "∞",   "label": "CURIOSITY",          "note": "the real skill",      "countup": False, "value": 0,   "suffix": ""},
]

# ── Photos ────────────────────────────────────────────────────────────────────
PHOTOS = [
    {"src": "/static/images/photo1.jpg", "alt": "Misty mountains, Coorg"},
    {"src": "/static/images/photo2.jpg", "alt": "Ancient temple, South India"},
    {"src": "/static/images/photo3.jpg", "alt": "Mountain road, Ladakh"},
    {"src": "/static/images/photo4.jpg", "alt": "Silhouette at sunset"},
    {"src": "/static/images/photo5.jpg", "alt": "Vintage film camera"},
    {"src": "/static/images/photo6.jpg", "alt": "Street life, India"},
]

messages = []

# ── Routes ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html",
        projects=PROJECTS,
        experience=EXPERIENCE,
        certs=CERTS,
        stats=STATS,
        photos=PHOTOS,
        year=datetime.now().year,
    )

@app.route("/api/contact", methods=["POST"])
def contact():
    d     = request.get_json(silent=True) or {}
    name  = d.get("name",    "").strip()
    email = d.get("email",   "").strip()
    msg   = d.get("message", "").strip()
    if not name or not email or not msg:
        return jsonify({"ok": False, "error": "All fields are required."}), 400
    messages.append({"name": name, "email": email, "message": msg,
                     "ts": datetime.now().isoformat()})
    print(f"[contact] {name} <{email}>: {msg[:80]}")
    return jsonify({"ok": True, "message": "Message received!"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
