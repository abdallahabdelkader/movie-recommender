# Movie Recommender (rule-based, no AI libraries)
# Idea: ask 3 questions. Every tag of a movie that matches the answers adds points.
# Show the top 3 movies and explain WHY (which tags matched).

# Knowledge: 12 movies, each with a genre, a mood and a length
MOVIES = [
    {"name": "Toy Story",       "genre": "comedy",  "mood": "happy",   "length": "short"},
    {"name": "The Mask",        "genre": "comedy",  "mood": "happy",   "length": "short"},
    {"name": "Home Alone",      "genre": "comedy",  "mood": "happy",   "length": "long"},
    {"name": "Die Hard",        "genre": "action",  "mood": "excited", "length": "long"},
    {"name": "Mad Max",         "genre": "action",  "mood": "excited", "length": "short"},
    {"name": "The Conjuring",   "genre": "horror",  "mood": "excited", "length": "long"},
    {"name": "Scream",          "genre": "horror",  "mood": "excited", "length": "short"},
    {"name": "The Notebook",    "genre": "romance", "mood": "sad",     "length": "long"},
    {"name": "Titanic",         "genre": "romance", "mood": "sad",     "length": "long"},
    {"name": "Inception",       "genre": "drama",   "mood": "excited", "length": "long"},
    {"name": "Forrest Gump",    "genre": "drama",   "mood": "sad",     "length": "long"},
    {"name": "Wall-E",          "genre": "drama",   "mood": "happy",   "length": "short"},
]
GENRES = ["comedy", "action", "horror", "romance", "drama"]
MOODS = ["happy", "sad", "excited"]

GENRE_POINTS = 2   # movie genre matches your favourite genre
MOOD_POINTS = 1    # movie mood matches your mood
SHORT_POINTS = 1   # you want short and the movie is short


def recommend(genre, mood, want_short, disliked=None):
    """Return the top 3 as a list of (score, name, reasons)."""
    results = []
    for movie in MOVIES:
        # bonus: remove the genre the user does not like
        if disliked and movie["genre"] == disliked:
            continue
        score = 0
        reasons = []
        if movie["genre"] == genre:
            score += GENRE_POINTS
            reasons.append(f"{genre} +{GENRE_POINTS}")
        if movie["mood"] == mood:
            score += MOOD_POINTS
            reasons.append(f"{mood} +{MOOD_POINTS}")
        if want_short and movie["length"] == "short":
            score += SHORT_POINTS
            reasons.append(f"short +{SHORT_POINTS}")
        results.append((score, movie["name"], reasons))
    # highest score first (ties: alphabetical, so the result is always the same)
    results.sort(key=lambda r: (-r[0], r[1]))
    return results[:3]


def ask_choice(question, options):
    """Ask until the answer is one of the options (wrong-input handling)."""
    while True:
        answer = input(f"{question} ({'/'.join(options)}): ").strip().lower()
        if answer in options:
            return answer
        print("Error: please type one of:", ", ".join(options))


def ask_yes_no(question):
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Error: please type yes or no.")


def run_tests():
    """5+ test cases: (genre, mood, want_short, disliked, expected first movie)."""
    tests = [
        ("comedy", "happy", True, None, "The Mask"),        # 4 points, tie -> alphabetical
        ("action", "excited", False, None, "Die Hard"),      # 3 points
        ("romance", "sad", False, None, "The Notebook"),     # 3 points
        ("horror", "excited", True, "horror", "Mad Max"),    # horror removed
        ("drama", "happy", True, None, "Wall-E"),            # 4 points
        ("comedy", "sad", False, None, "Home Alone"),        # 2 points
    ]
    passed = 0
    for genre, mood, short, disliked, expected in tests:
        top = recommend(genre, mood, short, disliked)
        actual = top[0][1]
        ok = actual == expected and len(top) == 3
        passed += ok
        print(("PASS" if ok else "FAIL"), "| expected:", expected, "| actual:", actual,
              "|", genre, mood, "short" if short else "any length")
    print(f"{passed}/{len(tests)} tests passed")


def main():
    print("=== Movie Recommender === (type 'tests' to run tests, 'quit' to exit)")
    while True:
        first = input("\nPress Enter to start (or 'tests' / 'quit'): ").strip().lower()
        if first == "quit":
            print("Bye!")
            break
        if first == "tests":
            run_tests()
            continue
        genre = ask_choice("Favourite genre?", GENRES)
        mood = ask_choice("Your mood?", MOODS)
        want_short = ask_yes_no("Do you want a short movie?")
        disliked = None
        if ask_yes_no("Is there a genre you hate?"):
            disliked = ask_choice("Which genre to remove?", GENRES)
        print("\nTop 3 for you:")
        for score, name, reasons in recommend(genre, mood, want_short, disliked):
            print(f"- {name} ({score} points): {' + '.join(reasons) if reasons else 'no match'}")


if __name__ == "__main__":
    main()
