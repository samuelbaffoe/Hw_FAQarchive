"""Console FAQ chatbot for the fictional Millbank Local History Archive."""

import argparse
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

ROOT = Path(__file__).resolve().parent
THRESHOLD = 0.32
REFUSAL = "I don't have that information in the archive FAQ. Please ask the archive desk."


class ArchiveFAQ:
    def __init__(self, faq_path=None):
        path = Path(faq_path) if faq_path else ROOT / "faq.json"
        self.entries = json.loads(path.read_text(encoding="utf-8"))
        self.questions = [
            (i, q) for i, entry in enumerate(self.entries) for q in entry["questions"]
        ]
        texts = [q for _, q in self.questions]
        self.words = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.chars = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        self.word_index = self.words.fit_transform(texts)
        self.char_index = self.chars.fit_transform(texts)

    def lookup(self, question):
        # TF-IDF rows are L2-normalized, so linear_kernel computes cosine similarity.
        word = linear_kernel(self.words.transform([question]), self.word_index)[0]
        char = linear_kernel(self.chars.transform([question]), self.char_index)[0]
        scores = 0.45 * word + 0.55 * char
        best = int(scores.argmax())
        score = float(scores[best])
        entry = self.entries[self.questions[best][0]]
        if score < THRESHOLD:
            return None, REFUSAL, score
        return entry["id"], entry["answer"], score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?", help="Optional single question to answer and exit")
    args = parser.parse_args()
    bot = ArchiveFAQ()
    if args.question is not None:
        print(bot.lookup(args.question)[1])
        return
    print("Millbank Local History Archive FAQ (type /quit to exit)")
    while True:
        try:
            query = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not query:
            continue
        if query.lower() == "/quit":
            break
        print(bot.lookup(query)[1])


if __name__ == "__main__":
    main()
