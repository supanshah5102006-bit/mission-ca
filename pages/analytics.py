from nicegui import ui

from chapters import PAPERS
from progress import is_completed


PRIMARY = "#4F46E5"
SUCCESS = "#16A34A"
WARNING = "#F97316"
PURPLE = "#7C3AED"


def count_topics(node):

    children = node.get(
        "children",
        [],
    )

    if not children:

        return (
            1,
            1 if is_completed(
                node["title"]
            ) else 0,
        )

    total = 0
    completed = 0

    for child in children:

        t, c = count_topics(
            child
        )

        total += t
        completed += c

    return total, completed


def get_statistics():

    paper_stats = []

    overall_total = 0
    overall_completed = 0

    for paper in PAPERS:

        total = 0
        completed = 0

        for node in paper["children"]:

            t, c = count_topics(
                node
            )

            total += t
            completed += c

        progress = (
            completed / total
            if total else 0
        )

        paper_stats.append({

            "paper": paper,

            "total": total,

            "completed": completed,

            "remaining": total - completed,

            "progress": progress,

        })

        overall_total += total

        overall_completed += completed

    overall_progress = (

        overall_completed / overall_total

        if overall_total else 0

    )

    return (

        paper_stats,

        overall_total,

        overall_completed,

        overall_progress,

    )
def summary_card(
    icon,
    title,
    value,
    color,
):

    with ui.card().style(f"""
        width:320px;
        border-radius:22px;
        border-top:6px solid {color};
        padding:22px;
    """).classes(
        "shadow-xl"
    ):

        ui.icon(
            icon
        ).style(
            f"""
            font-size:42px;
            color:{color};
            """
        )

        ui.label(
            title
        ).classes(
            "text-grey-6"
        )

        ui.label(
            str(value)
        ).style(
            f"""
            font-size:34px;
            font-weight:bold;
            color:{color};
            """
        )


def paper_card(data):

    paper = data["paper"]

    with ui.card().style(f"""
        border-left:8px solid {paper["color"]};
        border-radius:22px;
        min-height:250px;
        width:100%;
    """).classes(
        "shadow-xl q-pa-lg"
    ):

        ui.label(
            f'Paper {paper["paper"]}'
        ).classes(
            "text-grey-6"
        )

        ui.label(
            paper["title"]
        ).classes(
            "text-xl font-bold"
        )

        ui.space()

        ui.linear_progress(
            value=data["progress"]
        ).props(
            "rounded color=green"
        ).classes(
            "w-full"
        )

        ui.space()

        with ui.row().classes(
            "w-full justify-between"
        ):

            ui.label(
                f'Completed: {data["completed"]}'
            )

            ui.label(
                f'Remaining: {data["remaining"]}'
            )

        ui.space()

        with ui.row().classes(
            "w-full justify-between items-center"
        ):

            ui.circular_progress(
                value=data["progress"],
                size="70px",
                show_value=False,
            ).props(
                "color=green"
            )

            ui.label(
                f'{round(data["progress"]*100)}%'
            ).classes(
                "text-2xl font-bold text-green"
            )
def analytics():

    papers, overall_total, overall_completed, overall_progress = get_statistics()

    overall_remaining = (
        overall_total -
        overall_completed
    )

    with ui.column().classes(
        "w-full q-pa-xl"
    ):

        ui.label(
            "📊 Analytics"
        ).classes(
            "text-4xl font-bold text-indigo-700"
        )

        ui.label(
            "Track your CA Intermediate Progress"
        ).classes(
            "text-lg text-grey-6"
        )

        ui.space()

        with ui.row().classes(
            "w-full justify-between"
        ):

            summary_card(
                "check_circle",
                "Completed",
                overall_completed,
                SUCCESS,
            )

            summary_card(
                "pending_actions",
                "Remaining",
                overall_remaining,
                WARNING,
            )

            summary_card(
                "analytics",
                "Completion",
                f"{round(overall_progress*100)}%",
                PURPLE,
            )

        ui.space()

        ui.label(
            "Paper-wise Progress"
        ).classes(
            "text-2xl font-bold text-indigo-700"
        )

        ui.space() 
        with ui.grid(
            columns=3
        ).classes(
            "w-full q-gutter-lg"
        ):

            for paper in papers:

                paper_card(
                    paper
                )

        ui.space()

        with ui.card().style("""
            border-radius:24px;
            background:linear-gradient(135deg,#4F46E5,#7C3AED);
            color:white;
        """).classes(
            "w-full shadow-xl q-pa-xl"
        ):

            ui.label(
                "Overall Progress"
            ).classes(
                "text-3xl font-bold"
            )

            ui.space()

            with ui.row().classes(
                "w-full justify-between items-center"
            ):

                with ui.column():

                    ui.label(
                        f"{overall_completed} Topics Completed"
                    ).classes(
                        "text-lg"
                    )

                    ui.label(
                        f"{overall_remaining} Topics Remaining"
                    ).classes(
                        "text-lg"
                    )

                with ui.column().classes(
                    "items-center"
                ):

                    ui.circular_progress(
                        value=overall_progress,
                        size="120px",
                        show_value=False,
                    ).props(
                        "color=white track-color=grey-4"
                    )

                    ui.label(
                        f"{round(overall_progress*100)}%"
                    ).classes(
                        "text-3xl font-bold"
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

        ui.separator()

        ui.space()

        ui.label(
            "📈 Keep going! Every completed topic brings you one step closer to becoming a Chartered Accountant."
        ).classes(
            "text-center text-grey-6 w-full text-lg"
        )           