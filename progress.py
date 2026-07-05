import json
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

PROGRESS_FILE = DATA_DIR / "progress.json"


def load_progress():
    if not PROGRESS_FILE.exists():
        return {
            "completed_chapters": []
        }

    try:
        with open(
            PROGRESS_FILE,
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)

    except Exception:
        return {
            "completed_chapters": []
        }


def save_progress(progress):

    with open(
        PROGRESS_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            progress,
            file,
            indent=4,
            ensure_ascii=False,
        )


def get_completed():

    progress = load_progress()

    return progress.get(
        "completed_chapters",
        [],
    )


def completed_count():

    return len(
        get_completed()
    )


def is_completed(chapter):

    return (
        chapter in get_completed()
    )


def mark_completed(chapter):

    progress = load_progress()

    completed = progress.setdefault(
        "completed_chapters",
        [],
    )

    if chapter not in completed:

        completed.append(
            chapter
        )

        save_progress(
            progress
        )


def mark_incomplete(chapter):

    progress = load_progress()

    completed = progress.setdefault(
        "completed_chapters",
        [],
    )

    if chapter in completed:

        completed.remove(
            chapter
        )

        save_progress(
            progress
        )


def completion_percentage(total_chapters):

    if total_chapters <= 0:
        return 0

    return (
        completed_count()
        / total_chapters
    )


def reset_progress():

    save_progress(
        {
            "completed_chapters": []
        }
    )


def get_remaining(total_chapters):

    return max(
        0,
        total_chapters - completed_count()
    )


def paper_progress(topic_list):

    completed = 0

    for topic in topic_list:

        if is_completed(topic):

            completed += 1

    total = len(topic_list)

    percentage = (
        completed / total
        if total else 0
    )

    return {
        "completed": completed,
        "remaining": total - completed,
        "total": total,
        "percentage": percentage,
    }