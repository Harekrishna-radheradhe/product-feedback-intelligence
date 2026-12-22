# Product Feedback Intelligence

An open-source, AI-assisted portfolio project for analyzing fictional consumer-product feedback. It demonstrates a reproducible business-analysis workflow using a local machine-learning model, rather than a production-ready accuracy claim.

## Project demonstration

[![Product Feedback Intelligence dashboard — click to watch the video demonstration](assets/demo-preview.webp)](https://drive.google.com/file/d/1I_EaIoxuShhYbiOMsXd9UP82ipVIFST_/view)

**[▶ Watch the video demonstration](https://drive.google.com/file/d/1I_EaIoxuShhYbiOMsXd9UP82ipVIFST_/view)** · Opens the video player in Google Drive.

The demo walks through the dashboard, sentiment and topic classification, model validation, CSV upload, and exporting analyzed feedback using fictional data.

## Features

- Sentiment and product-topic classification with supervised NLP.
- Customer feedback dashboard, product comparisons, and prioritized complaint topics.
- Search/filter individual predictions and export results to CSV.
- Reproducible validation with manually assigned expected labels.
- Local-only execution with no API key, no external services, and no third-party Python packages.

## Quick start

## Run on Windows

1. On GitHub, choose **Code → Download ZIP**, then extract the ZIP completely. Alternatively, clone the repository using Git and open the project folder.
2. Install Python 3.10 or newer if not installed. Python 3.11 is fine. In Command Prompt, run `py --version` to check.
3. Double-click **START_WINDOWS.bat**. A browser should open automatically. Keep the black terminal window open.
4. If the browser does not open, copy the local address printed in the terminal, typically http://127.0.0.1:8765, into Chrome or Edge.
5. Click **Analyze sample reviews**. Click **Review details** to filter/search individual predictions, and **Model validation → Run validation** to compare model predictions to manually labeled examples.
6. Try the included `new_reviews.csv` with the CSV upload control. Click **Export results** to download predictions.
7. Close the terminal or press Ctrl+C to stop. No API key, paid plan, or pip install required.

Alternative: open Command Prompt in the extracted folder and run `py -3.11 app.py` if Python 3.11 is installed, or `python app.py`. Run `py -0p` to list installed Python versions.

On macOS/Linux, open a terminal in the project folder, run `python3 app.py`, and open the printed local URL.

## What makes this AI?

Two supervised multinomial Naive Bayes models learn how words and adjacent word pairs relate to labeled classes. One model predicts Positive / Neutral / Negative. The other predicts Assembly, Durability, Packaging & delivery, Missing parts, Design & usability, or General. The models learn from 108 fictional labeled reviews at startup. Laplace smoothing prevents unseen class-word combinations from getting zero probability. The model is local and does not use an LLM.

Python computes totals and negative rates from model predictions. Suggested actions use a fixed topic-to-action mapping; those recommendations are **not generative AI**. Browser interface: HTML, CSS and JavaScript; server: Python's standard library.

## CSV format

```csv
product,review
Deck box,The plastic cracked and the hinge broke.
Patio chair,Easy to open and fits my space perfectly.
```

Use fictional or permitted, nonconfidential content only, UTF-8 CSV, 1–1,000 rows, and <=3 MB. All reviews are analyzed locally. No uploads to external services. The local server listens on 127.0.0.1 only. This is not meant to be exposed to the internet.

## Validation

`py -3 -m unittest -v test_model` and `py -3 model.py`

Training: 108 hand-authored synthetic labeled examples (six per sentiment/topic combination). Held-out check: 30 separate synthetic reviews with manually assigned expected labels. The included sample dataset uses those same 30 texts with expected labels removed; the validation screen compares predictions against the separate label file. The two training/test sets have no exact duplicate reviews.

Measured in the development environment:
- Sentiment: 27/30 correct (90%).
- Topic: 29/30 correct (96.7%).
- Sample predictions: 10 positive, 8 neutral, 12 negative.
- Negative topics: durability and packaging/delivery tie at 3 each.
- Deck box: 7 negative predictions out of 11 reviews.

These are small synthetic test results, not real-world accuracy, not independent external evaluation, and not evidence of company impact. Mixed sentiments, negation, new vocabulary, class imbalance, multilingual reviews and multiple issues per review need additional testing. Unfamiliar-word flags are a heuristic, not calibrated uncertainty. An unknown input still receives a prediction. In practice review individual comments before acting.

## Project structure

- app.py — local HTTP server
- index.html — dashboard and client interactions
- model.py — training, predictions, validation and aggregation
- training_reviews.csv — labeled synthetic training data
- validation_reviews.csv — separate labeled test data
- sample_reviews.csv — dashboard demo data (validation texts without labels)
- new_reviews.csv — optional fresh upload for the demo
- make_data.py — reproducibly regenerates the datasets
- test_model.py — unit tests
- START_WINDOWS.bat — Windows launcher
- CONTRIBUTING.md — instructions for forks, tests and pull requests

## Troubleshooting

- Python launcher refers to a missing version: run `py -0p`, then select a working version explicitly, for example `py -3.11 app.py`. The launcher now tries Python 3.11 first, then a working Python 3 default, then Python on PATH.
- Python not found: check `py --version` or `python --version`, install Python from python.org if needed, then restart Command Prompt.
- Page doesn't open: copy the address from the terminal. If the default port is busy the server selects another local port.
- CSV error: ensure the first row has lowercase columns `product,review`, no blank cells, and save as UTF-8 CSV.
- A warning about an untrusted downloaded batch file: you can inspect the source and run `py -3 app.py` directly instead.
- No package installation is required. Do not share a secret API key or real employee/customer data.

## How to contribute

Fork the repository, choose an improvement, run the tests, and submit a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow and upgrade roadmap. Bug reports and ideas are welcome through GitHub Issues.

## License and attribution

MIT license for code. Demo text is fictional. No employer affiliation or actual company data. This project was developed with AI coding assistance; implementation and test results are documented openly.
