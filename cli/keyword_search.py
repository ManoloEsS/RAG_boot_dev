from itertools import islice

from search_utils import DEFAULT_SEARCH_LIMIT, Movie, load_movies


def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[Movie]:
    movies = load_movies()
    # use generator instead of list comprehension
    results = (m for m in movies if query in m["title"].lower())
    # return only limit generated results
    return list(islice(results, limit))
