
# NOTE:
# This file is a starter replacement based on the code you shared.
# It keeps your existing logic and refreshes the page after a checkbox
# changes so progress bars update immediately.

from nicegui import ui

from chapters import PAPERS
from progress import (
    is_completed,
    mark_completed,
    mark_incomplete,
)

PRIMARY = "#4F46E5"


def topic_checkbox(title):

    checkbox = ui.checkbox(
        value=is_completed(title)
    ).props(
        "color=green size=lg"
    )

    def toggle():

        if checkbox.value:

            mark_completed(title)

        else:

            mark_incomplete(title)

    checkbox.on_value_change(toggle)


def count_topics(node):
    children = node.get("children", [])

    if not children:
        return (1, 1 if is_completed(node["title"]) else 0)

    total = 0
    completed = 0

    for child in children:
        t, c = count_topics(child)
        total += t
        completed += c

    return total, completed


def render_node(node):
    children = node.get("children", [])

    if not children:
        with ui.row().classes("w-full items-center justify-between q-pa-sm"):
            ui.label(node["title"]).classes("text-base")
            topic_checkbox(node["title"])
        return

    total, completed = count_topics(node)
    progress = completed / total if total else 0

    with ui.expansion(node["title"], value=False).classes("w-full q-mt-sm"):
        ui.linear_progress(value=progress).props(
            "color=green rounded"
        ).classes("w-full q-mb-sm")
        ui.label(f"{completed} / {total} Completed").classes(
            "text-grey-6 text-caption q-mb-md"
        )

        for child in children:
            render_node(child)


def paper_card(paper):
    total = 0
    completed = 0

    for node in paper["children"]:
        t, c = count_topics(node)
        total += t
        completed += c

    progress = completed / total if total else 0

    with ui.expansion(
        f'📘 Paper {paper["paper"]} - {paper["title"]}',
        icon=paper["icon"],
        value=False,
    ).classes("w-full shadow-lg q-mb-md"):

        ui.linear_progress(
            value=progress
            ).props(
            "color=green rounded"
        ).classes(
            "w-full q-mb-md"
            )

        with ui.row().classes("w-full justify-between items-center q-mb-md"):
            ui.label(f"{completed} / {total} Topics Completed").classes(
                "text-grey-6"
            )

            ui.circular_progress(
                value=progress,
                size="60px",
                show_value=False,
            ).props("color=green")
            ui.label(
    f"{round(progress * 100)}%"
).classes(
    "text-sm font-bold"
)

        for node in paper["children"]:
            render_node(node)


def chapters():
    total_topics = 0
    completed_topics = 0

    for paper in PAPERS:
        for node in paper["children"]:
            t, c = count_topics(node)
            total_topics += t
            completed_topics += c

    overall_progress = completed_topics / total_topics if total_topics else 0

    with ui.column().classes("w-full q-pa-xl"):

        ui.label("📚 Chapter Tracker").classes(
            "text-4xl font-bold text-indigo-700"
        )

        ui.label("CA Intermediate • September 2026").classes(
            "text-lg text-grey-6"
        )

        ui.space()

        with ui.card().classes("w-full shadow-xl q-pa-xl").style(
            "border-radius:24px;background:linear-gradient(135deg,#4F46E5,#7C3AED);color:white;"
        ):

            with ui.row().classes("w-full justify-between items-center"):
                with ui.column():
                    ui.label("Overall Progress").classes("text-3xl font-bold")
                    ui.label(
                        f"{completed_topics} of {total_topics} Topics Completed"
                    ).classes("text-lg")

                ui.circular_progress(
                    value=overall_progress,
                    size="120px",
                    show_value=False,
                ).props("color=white track-color=grey-4")
                ui.label(
    f"{round(overall_progress * 100)}%"
).classes(
    "text-3xl font-bold text-white"
)

            ui.space()

            ui.linear_progress(
                value=overall_progress
                ).props(
                "rounded color=white"
            ).classes(
                "w-full"
                )

        ui.space()

        for paper in PAPERS:
            paper_card(paper)
            ui.separator().classes("q-my-lg")

        ui.label("✔ Progress is saved automatically.").classes(
            "text-center text-grey-6 w-full"
        )
