"""Synthetic demo of tender normalisation and duplicate detection."""
from dataclasses import dataclass
import hashlib, re

@dataclass(frozen=True)
class Tender:
    title: str
    organisation: str
    deadline: str
    category: str = "uncategorised"

def fingerprint(t: Tender) -> str:
    text = re.sub(r"[^a-z0-9]+", " ", f"{t.title} {t.organisation} {t.deadline}".lower()).strip()
    return hashlib.sha256(text.encode()).hexdigest()

def categorise(title: str) -> str:
    title = title.lower()
    rules = {
        "construction": ("construction", "renovation", "building"),
        "supply": ("supply", "procurement", "equipment"),
        "consultancy": ("consultancy", "consulting", "advisory"),
        "it": ("software", "website", "ict", "computer"),
    }
    for category, words in rules.items():
        if any(word in title for word in words):
            return category
    return "other"

def deduplicate(items):
    seen, result = set(), []
    for item in items:
        key = fingerprint(item)
        if key not in seen:
            seen.add(key)
            result.append(Tender(item.title, item.organisation, item.deadline, categorise(item.title)))
    return result
