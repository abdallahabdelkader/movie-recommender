# Movie Recommender

A small rule-based movie recommender written for the Introduction to Artificial Intelligence course (team Code Pilots). It uses no AI libraries: the "intelligence" is a weighted rule set that scores every movie against the user's answers and explains each pick.

## How it works

- 12 movies, each tagged with a genre, a mood and a length.
- The program asks for a favourite genre, the current mood, whether the user wants a short film, and optionally a genre to leave out.
- Scoring: genre +2, mood +1, short film +1 when the user asked for a short one. Ties are broken alphabetically, so the same answers always give the same result.
- The top 3 are printed with the reason behind each score, for example `Wall-E (4 points): drama +2 + happy +1 + short +1`.

## Run it

```
python movie_recommender.py
```

Type `tests` at the prompt to run the built-in tests, `quit` to exit.

## Input handling

Every answer is checked against the accepted options. Anything else is rejected and the question is asked again, so a wrong answer never crashes the program.

## Tests

`tests` runs 6 cases, including one where the disliked genre removes the movie that would otherwise score highest.
