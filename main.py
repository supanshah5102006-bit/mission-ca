from nicegui import ui

from pages.dashboard import dashboard
from pages.chapters import chapters
from pages.analytics import analytics
from pages.notes import notes
from progress import reset_progress

ui.page_title("CA Mission 2026")

ui.colors(
    primary="#4F46E5",
    secondary="#7C3AED",
    accent="#F59E0B",
    positive="#22C55E",
)

drawer = ui.left_drawer(value=True).classes("bg-slate-900 text-white")

content = None


def show(page):
    content.clear()
    with content:
        page()


def open_dashboard():
    show(dashboard)


def open_chapters():
    show(chapters)


def open_analytics():
    show(analytics)


def open_notes():
    show(notes)


def confirm_reset():
    with ui.dialog() as dialog, ui.card():
        ui.label("Reset all chapter progress?")
        with ui.row():
            ui.button(
                "Cancel",
                on_click=dialog.close,
            )
            def do_reset():
                reset_progress()
                dialog.close()
                ui.notify("Progress reset successfully.")
                open_dashboard()
            ui.button(
                "Reset",
                color="negative",
                on_click=do_reset,
            )
    dialog.open()


with ui.header().classes("bg-indigo-700 text-white items-center"):
    ui.button(
        icon="menu",
        on_click=lambda: drawer.toggle(),
    ).props("flat color=white")

    ui.label("🎓 CA Mission 2026").classes(
        "text-2xl font-bold"
    )

    ui.space()

    ui.label("September 2026").classes(
        "text-lg"
    )


with drawer:
    ui.label("Navigation").classes(
        "text-xl font-bold q-pa-md"
    )

    ui.separator()

    for text, func in [
        ("🏠 Dashboard", open_dashboard),
        ("📚 Chapters", open_chapters),
        ("📊 Analytics", open_analytics),
        ("📝 Notes", open_notes),
    ]:
        ui.button(
            text,
            on_click=func,
        ).props(
            "flat color=white"
        ).classes(
            "w-full justify-start q-my-sm"
        )

    ui.space()
    ui.separator()

    ui.button(
        "🔄 Reset Progress",
        on_click=confirm_reset,
    ).props(
        "flat color=red"
    ).classes(
        "w-full justify-start q-my-sm"
    )

    ui.space()

    ui.label(
        "CA Mission 2026"
    ).classes(
        "text-grey-5 text-center q-pa-md"
    )

with ui.column().classes("w-full") as content:
    dashboard()

with ui.footer().classes(
    "bg-white text-grey-7 justify-center"
):
    ui.label(
        "© 2026 CA Mission | Built with NiceGUI"
    ).classes("text-sm")

ui.run(
    title="CA Mission 2026",
    favicon="🎓",
    reload=False,
    native=True,
)
