from datetime import date

QUOTES = [
    "Success is the sum of small efforts repeated every day.",
    "Consistency beats motivation.",
    "One chapter today is one step closer to AIR.",
    "Dream big. Study bigger.",
    "Don't stop until you're proud.",
    "Discipline creates freedom.",
    "Today's sacrifice is tomorrow's success.",
    "Every page you finish is progress.",
    "Focus on progress, not perfection.",
    "Small daily improvements lead to massive success.",
]

def get_quote():
    today = date.today()
    return QUOTES[today.toordinal() % len(QUOTES)]

def get_today_focus():
    return {
        "practical": "Advanced Accounts",
        "chapter1": "AS 15 – Employee Benefits",
        "theory": "Corporate & Other Laws",
        "chapter2": "Prospectus",
    }