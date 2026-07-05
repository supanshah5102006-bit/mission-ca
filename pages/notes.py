
from nicegui import ui
import json
import os

NOTES_FILE = "notes.json"

SUBJECTS = [
    ("📘", "Accounts", "Advanced Accounting"),
    ("⚖", "Law", "Corporate & Other Laws"),
    ("💰", "Tax", "Taxation"),
    ("📊", "Cost", "Cost & Management Accounting"),
    ("✔", "Audit", "Auditing & Ethics"),
    ("📈", "FM-SM", "Financial Management & Strategic Management"),
]

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_notes(data):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

notes_data = load_notes()

def notes():
    state = {"subject": SUBJECTS[0][2], "editor": None}
    editor_container = None
    status = None

    def save_current():
        if state["editor"] is None:
            return
        notes_data[state["subject"]] = state["editor"].value
        save_notes(notes_data)
        status.set_text(f"💾 Saved: {state['subject']}")

    def open_subject(title):
        save_current()
        state["subject"] = title
        editor_container.clear()
        with editor_container:
            ui.label(title).classes("text-2xl font-bold q-mb-md")
            state["editor"] = ui.textarea(
                value=notes_data.get(title, "")
            ).props("outlined autogrow").classes("w-full").style("min-height:500px;")
            state["editor"].on("blur", lambda e: save_current())

    with ui.column().classes("w-full q-pa-xl"):
        ui.label("📝 Notes").classes("text-4xl font-bold text-indigo-700")
        ui.label("Personal Study Notebook").classes("text-lg text-grey-6")
        ui.space()

        with ui.row().classes("w-full").style("display:flex;flex-wrap:wrap;gap:10px;"):
            for icon, short, title in SUBJECTS:
                ui.button(
                    f"{icon} {short}",
                    on_click=lambda e=None, t=title: open_subject(t),
                ).props("outline color=primary").style(
                    "width:220px;height:52px;border-radius:10px;"
                )

        ui.separator()
        ui.space()

        editor_container = ui.column().classes("w-full")
        status = ui.label("").classes("text-green")

        open_subject(SUBJECTS[0][2])

        ui.space()
        ui.separator()
        ui.label("✓ Notes are saved automatically when you leave the text box or switch subjects.").classes("text-grey-6")
