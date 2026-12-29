# Contributing

Thanks for helping. Small fixes can go straight to a pull request. For anything bigger, please open an issue first so nobody does work twice.

## What helps most

- **Corrections.** A wrong clue is worse than a missing one.
- **Quiz questions.** Two sentences at most, in your own words, with one clear answer. Please do not copy problem statements from other sites.
- **Translations.** Put them in `translations/<language code>/` with the same file names. Leave the code alone.
- **New languages.** Add a block to every template in `patterns/`, then add the language to `tests/run.py`.

## Code

The code on the pages is what gets tested. After changing it, run:

```
python3 tests/run.py
```

Keep templates short, use the same names in every language, and comment only the lines people get wrong.

## Animations

The pictures are drawn by `tools/draw.py`, which needs Pillow:

```
pip install pillow
python3 tools/draw.py                 # everything
python3 tools/draw.py sliding-window  # one
```

## Style

Plain words, short pages, and no jargon without an explanation. If a page can lose a sentence, it should.
