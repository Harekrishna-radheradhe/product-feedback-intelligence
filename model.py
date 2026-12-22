"""Small offline supervised NLP classifier (multinomial Naive Bayes)."""
import csv
import io
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SENTIMENTS = ("Positive", "Neutral", "Negative")
TOPICS = ("Assembly", "Durability", "Packaging & delivery", "Missing parts", "Design & usability", "General")
ACTIONS = {
    "Assembly": "Review assembly instructions and test them with first-time users.",
    "Durability": "Inspect reported failure modes and prioritize quality testing.",
    "Packaging & delivery": "Review protective packaging and investigate shipping damage.",
    "Missing parts": "Audit packing checklists and replacement-part handling.",
    "Design & usability": "Review usability feedback with the product design team.",
    "General": "Read individual reviews and investigate recurring concerns."
}

def features(text):
    words = re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower())
    return words + [" ".join(pair) for pair in zip(words, words[1:])]

class NaiveBayes:
    def fit(self, examples):
        self.docs = Counter()
        self.counts = defaultdict(Counter)
        self.vocab = set()
        for text, label in examples:
            tokens = features(text)
            self.docs[label] += 1
            self.counts[label].update(tokens)
            self.vocab.update(tokens)
        self.totals = {label: sum(c.values()) for label, c in self.counts.items()}
        return self

    def predict(self, text):
        tokens = Counter(t for t in features(text) if t in self.vocab)
        scores = {}
        for label, n in self.docs.items():
            denom = self.totals[label] + len(self.vocab)
            scores[label] = math.log(n / sum(self.docs.values())) + sum(
                count * math.log((self.counts[label][term] + 1) / denom)
                for term, count in tokens.items()
            )
        return max(scores, key=scores.get), len(tokens)

def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def train():
    rows = read_rows(ROOT / "training_reviews.csv")
    return (
        NaiveBayes().fit((r["review"], r["sentiment"]) for r in rows),
        NaiveBayes().fit((r["review"], r["topic"]) for r in rows),
    )

MODELS = train()

def parse_csv(raw):
    reader = csv.DictReader(io.StringIO(raw.lstrip("\ufeff")))
    if not reader.fieldnames or not {"product", "review"}.issubset(reader.fieldnames):
        raise ValueError("CSV needs product and review columns (lowercase).")
    rows = []
    for row in reader:
        product, review = (row.get("product") or "").strip(), (row.get("review") or "").strip()
        if not product or not review:
            raise ValueError(f"Missing product or review on CSV row {reader.line_num}.")
        if len(product) > 100 or len(review) > 2000:
            raise ValueError("Product names must be <=100 characters and reviews <=2,000 characters.")
        rows.append({"product": product, "review": review})
        if len(rows) > 1000:
            raise ValueError("Please use at most 1,000 reviews.")
    if not rows:
        raise ValueError("CSV contains no reviews.")
    return rows

def analyse(rows):
    results = []
    for row in rows:
        sentiment, known_s = MODELS[0].predict(row["review"])
        topic, known_t = MODELS[1].predict(row["review"])
        results.append(dict(row, sentiment=sentiment, topic=topic,
                            review_needed=known_s < 3 or known_t < 3))
    sentiments = Counter(r["sentiment"] for r in results)
    issues = Counter(r["topic"] for r in results if r["sentiment"] == "Negative")
    products = {}
    for r in results:
        p = products.setdefault(r["product"], {"product": r["product"], "total": 0, "negative": 0})
        p["total"] += 1
        p["negative"] += r["sentiment"] == "Negative"
    return {
        "rows": results, "total": len(results),
        "sentiments": {s: sentiments[s] for s in SENTIMENTS},
        "issues": [{"topic": t, "count": n, "action": ACTIONS[t]} for t, n in issues.most_common()],
        "products": sorted(products.values(), key=lambda p: (-p["negative"], p["product"])),
        "review_needed": sum(r["review_needed"] for r in results)
    }

def validate():
    gold = read_rows(ROOT / "validation_reviews.csv")
    predictions = analyse([{"product": r["product"], "review": r["review"]} for r in gold])["rows"]
    rows = []
    for g, p in zip(gold, predictions):
        rows.append(dict(p, expected_sentiment=g["sentiment"], expected_topic=g["topic"],
                         sentiment_correct=p["sentiment"] == g["sentiment"], topic_correct=p["topic"] == g["topic"]))
    return {"total": len(rows), "sentiment_correct": sum(r["sentiment_correct"] for r in rows),
            "topic_correct": sum(r["topic_correct"] for r in rows), "rows": rows}

if __name__ == "__main__":
    result = validate()
    print(f"Sentiment: {result['sentiment_correct']}/{result['total']}")
    print(f"Topic: {result['topic_correct']}/{result['total']}")
    for row in result["rows"]:
        if not row["sentiment_correct"] or not row["topic_correct"]:
            print(row["review"], "=>", row["sentiment"], row["topic"], "| expected", row["expected_sentiment"], row["expected_topic"])
