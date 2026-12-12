# Local History Archive FAQ Chatbot (Homework 26)

Author: Samuel Baffoe  
Course: ELESB21501, Text and Natural Language Processing  

A simple console FAQ chatbot for the fictional Millbank Local History Archive using TF-IDF retrieval with a refusal threshold for out-of-scope questions.

## Data source

`faq.json` contains 8 self-created desk-guide entries (21 example question phrasings) for a fictional local history archive ("Millbank desk guide v1.0"). The opening hours, collection date ranges, and reading-room rules are fictional sample data and contain no personal information.

## How it works

The chatbot builds two TF-IDF indices over the 21 FAQ question phrasings:
- Word n-grams `(1, 2)` with English stop words removed (weight: 45%)
- Character n-grams `(3, 5)` within word boundaries (`char_wb`, weight: 55%)

For each user query, it computes cosine similarity against both indices and takes the weighted sum. If the best-matching phrasing scores at least `0.32`, the bot returns that entry's stored answer; otherwise it declines and refers the visitor to the archive desk.

## Setup and usage

Tested with Python 3.14 and `scikit-learn==1.8.0`.

```bash
python -m venv .venv
```

Activate the environment (Windows PowerShell: `.\.venv\Scripts\Activate.ps1`, macOS/Linux: `source .venv/bin/activate`), install dependencies, and run:

```bash
python -m pip install -r requirements.txt
python chatbot.py
```

Type one question per line, or `/quit` to exit. You can also pass a single question as a command-line argument:

```bash
python chatbot.py "What hours is the reading room open to visitors?"
python chatbot.py "What is the date range of your historic maps?"
python chatbot.py "How is the Millbank Gazette stored for readers?"
python chatbot.py "Can I take personal research photos of documents?"
python chatbot.py "How do I order a box from the catalogue?"
```

## Benchmark

To reproduce the 20-question evaluation (`cases.json` -> `results.json`):

```bash
python benchmark.py
```

The benchmark tests 5 direct, 5 paraphrased, 5 noisy (misspelled), and 5 unanswerable questions without using any test phrasings in `faq.json`.
