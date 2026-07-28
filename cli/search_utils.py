import json
import os
import string
from pathlib import Path
from typing import TypedDict

from nltk.stem import PorterStemmer

DEFAULT_SEARCH_LIMIT = 5

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "movies.json")
STOPWORDS_PATH = os.path.join(PROJECT_ROOT, "data", "stopwords.txt")
STEMMER = PorterStemmer()


class Movie(TypedDict):
    id: int
    title: str
    description: str


def cleanup_text(query: str) -> str:
    return query.lower().translate(str.maketrans("", "", string.punctuation))


def load_movies() -> list[Movie]:
    with open(DATA_PATH, "r") as f:
        data = json.load(f)
    return data["movies"]


def load_stopwords() -> list[str]:
    with open(STOPWORDS_PATH, "r") as sw:
        return [cleanup_text(w) for w in sw.read().splitlines()]


STOPWORDS = load_stopwords()

if __name__ == "__main__":
    print(STOPWORDS)
