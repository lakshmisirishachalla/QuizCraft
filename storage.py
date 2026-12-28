import json

DECK_FILE = "decks.json"
PROGRESS_FILE = "progress.json"


def load_decks():
    with open(DECK_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data["decks"]


def load_progress():
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_progress(progress):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def add_result(name, result):
    progress = load_progress()

    if name not in progress:
        progress[name] = []

    progress[name].append(result)
    save_progress(progress)


def get_stats(name):
    progress = load_progress()
    results = progress.get(name, [])
    stats = {}

    for result in results:
        deck = result["deck"]
        score = result["score"]
        total = result["total"]

        if deck not in stats:
            stats[deck] = {
                "attempts": 0,
                "best_score": 0,
                "total": total
            }

        stats[deck]["attempts"] += 1
        if score > stats[deck]["best_score"]:
            stats[deck]["best_score"] = score

    return stats
