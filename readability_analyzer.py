"""Readability Analyzer — Flesch Reading Ease, Flesch-Kincaid grade and counts.

Usage:
    python readability_analyzer.py "Your text here."
    python readability_analyzer.py --file essay.txt
"""
import argparse
import re
import sys

VOWELS = "aeiouy"


def count_syllables(word):
    """Estimate syllables in a word by counting vowel groups."""
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    count = 0
    prev_vowel = False
    for ch in word:
        is_vowel = ch in VOWELS
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def analyze(text):
    """Return readability stats for a piece of text."""
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = re.findall(r"[A-Za-z']+", text)
    syllables = sum(count_syllables(w) for w in words)
    n_sent = max(1, len(sentences))
    n_words = max(1, len(words))
    avg_words_per_sentence = n_words / n_sent
    avg_syllables_per_word = syllables / n_words
    flesch = 206.835 - 1.015 * avg_words_per_sentence - 84.6 * avg_syllables_per_word
    grade = 0.39 * avg_words_per_sentence + 11.8 * avg_syllables_per_word - 15.59
    if flesch >= 90:
        level = "Very easy — 5th grade"
    elif flesch >= 80:
        level = "Easy — 6th grade"
    elif flesch >= 70:
        level = "Fairly easy — 7th grade"
    elif flesch >= 60:
        level = "Standard — 8th-9th grade"
    elif flesch >= 50:
        level = "Fairly difficult — 10th-12th grade"
    elif flesch >= 30:
        level = "Difficult — college"
    else:
        level = "Very difficult — college graduate"
    return {
        "sentences": len(sentences),
        "words": len(words),
        "syllables": syllables,
        "avg_words_per_sentence": round(avg_words_per_sentence, 2),
        "flesch_reading_ease": round(flesch, 1),
        "flesch_kincaid_grade": round(grade, 1),
        "level": level,
    }


def main():
    parser = argparse.ArgumentParser(description="Analyse text readability.")
    parser.add_argument("text", nargs="?", help="Text to analyse")
    parser.add_argument("--file", help="Read text from a file instead")
    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file, encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = args.text
    else:
        parser.error("Provide text or --file.")

    stats = analyze(text)
    print(f"Sentences: {stats['sentences']}")
    print(f"Words: {stats['words']}")
    print(f"Syllables: {stats['syllables']}")
    print(f"Avg words / sentence: {stats['avg_words_per_sentence']}")
    print(f"Flesch Reading Ease: {stats['flesch_reading_ease']} ({stats['level']})")
    print(f"Flesch-Kincaid Grade: {stats['flesch_kincaid_grade']}")


if __name__ == "__main__":
    main()
