# 30 Days of AI Engineering

A hands-on learning and building journey from full-stack development to AI engineering.

**Starting point:** 4+ years of full-stack development experience with Node.js, React, APIs, and databases.  
**Goal:** Build practical AI engineering foundations and publish small, working portfolio projects.

> Portfolio rule: use public datasets and personal code only. Never publish employer code, data, credentials, screenshots, or confidential information.

## Daily routine

- **Learn:** about 1 hour
- **Build:** 1–2 hours
- **Share:** about 15 minutes for a LinkedIn progress post

## Progress tracker

| Day | Topic | Build | Status |
|---|---|---|---|
| 01 | LLM fundamentals: tokens, context windows, temperature, and cost | Python token-counting CLI | In progress |
| 02–30 | See the 30-day roadmap | Daily project work | Not started |

## Repository structure

```text
30-days-of-ai-engineering/
├── day-01/
│   ├── README.md
│   └── src/
│       └── token_counter.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup

Requirements: Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python day-01/src/token_counter.py --text "Explain how large language models work."
```

Count tokens from a file:

```bash
uv run python day-01/src/token_counter.py --file day-01/sample.txt
```

Estimate input cost by supplying the input price per one million tokens for the model/provider you are using:

```bash
uv run python day-01/src/token_counter.py \
  --text "Summarize this document." \
  --input-price-per-million 2.50
```

The default tokenizer is `o200k_base`, a tokenizer used by some OpenAI models. Token counts are tokenizer-specific; they are **not guaranteed to match Gemini, Groq, Anthropic, or every other model's tokenizer**. The cost calculation estimates input-token cost only. Check the provider's current pricing and billing rules before relying on an estimate.

## Secrets

Copy `.env.example` to `.env` when you need API credentials and put real keys only in `.env`. The `.env` file is ignored by Git. Never commit API keys.

## Weekly review

At the end of each week, update this README with what you learned, what you shipped, what was difficult, and what you will improve next.
