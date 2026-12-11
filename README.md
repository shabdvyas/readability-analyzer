# Readability Analyzer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Measure how easy your writing is to read — Flesch Reading Ease, Flesch-Kincaid grade level, and word/sentence/syllable counts.

## Features

- Flesch Reading Ease score with a plain-English difficulty level
- Flesch-Kincaid grade level
- Sentence, word, and syllable counts
- Analyse inline text or a whole file with `--file`

## How to Run

```bash
python readability_analyzer.py "The cat sat on the mat. It was a happy cat."
python readability_analyzer.py --file essay.txt
```

## Example Output

```
Sentences: 2
Words: 11
Syllables: 12
Avg words / sentence: 5.5
Flesch Reading Ease: 95.7 (Very easy — 5th grade)
Flesch-Kincaid Grade: 1.5
```

## Author

**Shabd Vyas** — Junior AI Engineer
