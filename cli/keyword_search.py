import string

from search_utils import DEFAULT_SEARCH_LIMIT, Movie, load_movies


def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[Movie]:
    movies = load_movies()
    matches: list[Movie] = []

    for movie in movies:
        if token_match(cleanup_text(query), cleanup_text(movie["title"])):
            matches.append(movie)
            if len(matches) >= limit:
                break

    return matches


def cleanup_text(query: str) -> str:
    return query.lower().translate(str.maketrans("", "", string.punctuation))


def tokenize_text(text: str) -> list[str]:
    tokens = []

    for tok in text.split():
        if tok:
            tokens.append(tok)
    return tokens


def token_match(processed_query: str, processed_title: str) -> bool:
    for token in tokenize_text(processed_query):
        for word in tokenize_text(processed_title):
            if token in word:
                return True

    return False


if __name__ == "__main__":
    print(tokenize_text("hello  my  name    is  manolo"))
