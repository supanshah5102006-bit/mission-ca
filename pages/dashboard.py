from datetime import date
from nicegui import ui

from utils.constants import (
    EXAM_DATE,
    TOTAL_CHAPTERS,
)

from quotes import get_quote
from progress import completed_count, completion_percentage

PRIMARY = "#4F46E5"
SUCCESS = "#16A34A"
WARNING = "#F97316"
PURPLE = "#9333EA"


def metric_card(icon, value, title, color):
    with ui.card().style(f"""
        width:220px;
        padding:28px;
        border-radius:22px;
        border-top:6px solid {color};
    """).classes("shadow-xl items-center"):
        ui.icon(icon).style(f"font-size:48px;color:{color};")
        ui.label(str(value)).style(
            f"font-size:34px;font-weight:700;color:{color};"
        )
        ui.label(title).classes("text-grey-7")


def hero_card():
    completed = completed_count()
    progress = completion_percentage(TOTAL_CHAPTERS)
    days_left = (EXAM_DATE - date.today()).days

    with ui.card().classes("""
        w-full max-w-6xl p-10 rounded-3xl shadow-xl
        bg-gradient-to-r from-indigo-600 to-purple-600 text-white
    """):

        with ui.row().classes("w-full items-center justify-between"):

            with ui.column().style("width:50%;"):
                ui.label("CA Intermediate September 2026").classes(
                    "text-4xl font-bold"
                )
                ui.label("Mission Clear CA").classes(
                    "text-xl opacity-90"
                )

                ui.space()

                ui.label(f"{days_left} Days Remaining").classes(
                    "text-5xl font-bold"
                )

                ui.label(
                    EXAM_DATE.strftime("%d %B %Y")
                ).classes("text-lg")

                ui.space()

                ui.circular_progress(
                    value=progress,
                    size="140px",
                    show_value=False,
                ).props("color=white track-color=grey-4")

                ui.label(
                    f"{round(progress * 100)}%"
                ).classes("text-3xl font-bold")

                ui.label(
                    f"{completed} / {TOTAL_CHAPTERS} Chapters"
                ).classes("text-lg")

            with ui.column().classes(
                "items-center justify-center"
            ).style("width:45%;"):

                ui.image(
                    "assets/images/study_desk.png"
                ).style("""
                    width:430px;
                    max-width:100%;
                    object-fit:contain;
                """)


def quote_card():
    with ui.card().classes(
        "w-full max-w-6xl p-6 rounded-2xl shadow-xl"
    ):
        ui.label("Quote of the Day").classes(
            "text-2xl font-bold text-indigo-700"
        )
        ui.label(f'"{get_quote()}"').classes(
            "text-lg italic q-mt-md"
        )


def dashboard():
    completed = completed_count()
    progress = completion_percentage(TOTAL_CHAPTERS)
    remaining = TOTAL_CHAPTERS - completed

    with ui.column().classes(
        "w-full items-center q-pa-xl"
    ):
        hero_card()

        ui.space()

        with ui.row().classes(
            "w-full justify-center q-gutter-lg"
        ):
            metric_card("menu_book", TOTAL_CHAPTERS, "Total Chapters", PRIMARY)
            metric_card("check_circle", completed, "Completed", SUCCESS)
            metric_card("pending_actions", remaining, "Remaining", WARNING)
            metric_card("analytics", f"{round(progress * 100)}%", "Progress", PURPLE)

        ui.space()
        quote_card()
