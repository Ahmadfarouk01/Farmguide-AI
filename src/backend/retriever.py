import re

from .safety import has_word

NOT_STATED = "not stated in source"

# Guide field -> words in a question that point to it.
# "plant" also matches "plants" and "planting".
TOPICS = {
    "planting_window": ["plant", "sow", "calendar"],
    "harvest_window": ["harvest", "matur", "storage", "store", "ready"],
    "soil": ["soil", "rain", "climate", "temperature", "sandy", "loam", "clay"],
    "season": ["season"],
    "spacing_seed_rate": ["spacing", "space", "apart", "distance", "seed"],
    "fertilizer": ["fertili", "npk", "urea", "manure", "nitrogen"],
    "pests": [
        "pest", "insect", "worm", "armyworm", "hole", "disease", "eating",
        "attack", "striga", "weed", "weevil", "borer",
    ],
    "yield": ["yield", "tonne", "how many bags"],
}


def find_crops(question: str, guide: list[dict]) -> list[dict]:
    """Return the guide entries for every crop named in the question."""
    text = question.lower()
    found = []
    for entry in guide:
        names = [entry["crop"], *entry.get("other_names", [])]
        if any(re.search(rf"\b{re.escape(n.lower())}(s|es)?\b", text) for n in names):
            found.append(entry)
    return found


def find_topics(question: str) -> list[str]:
    """Return the guide fields the question is about."""
    text = question.lower()
    return [field for field, words in TOPICS.items() if has_word(text, words)]


def get_facts(entry: dict, fields: list[str]) -> dict:
    """Return the chosen fields, leaving out anything the source doesn't state."""
    return {
        field: entry[field]
        for field in fields
        if entry.get(field) and entry[field] != NOT_STATED
    }


def search(question: str, guide: list[dict]) -> list[dict]:
    """Find the facts that match a question: one result per crop."""
    fields = find_topics(question) or list(TOPICS)
    results = []
    for entry in find_crops(question, guide):
        facts = get_facts(entry, fields)
        if facts:
            results.append({"entry": entry, "facts": facts})
    return results
