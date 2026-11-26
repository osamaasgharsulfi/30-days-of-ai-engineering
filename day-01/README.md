# Day 1 — LLM fundamentals and token counting

## Learning objectives

By the end of today, be able to explain:

1. **Tokens:** The chunks of text a model processes. A token can be a word, part of a word, punctuation, or whitespace. Tokens are not the same as words.
2. **Context window:** The maximum amount of tokenized input and conversation context a model can consider in one request. Exact limits depend on the model.
3. **Temperature:** A generation setting that influences output variability. Lower values generally make responses more focused and predictable; higher values generally allow more variation. The supported range and behavior depend on the model/provider.
4. **Cost:** Many API plans price input and output tokens separately, often per million tokens. Some providers also have caching, tool, image, or other billing rules.

## Build: a small token-counting CLI

The script at `src/token_counter.py`:

- Counts tokens in a text string or UTF-8 text file.
- Lets you select a `tiktoken` encoding.
- Optionally estimates input cost from a price you provide.

From the repository root:

```bash
uv sync
uv run python day-01/src/token_counter.py --text "Tokens are not the same as words."
uv run python day-01/src/token_counter.py --help
```

Try these experiments:

- Compare token counts for a short sentence and a longer paragraph.
- Compare `o200k_base` with `cl100k_base` for the same text.
- Count a text file, then add another paragraph and count again.
- Change the supplied input price and observe how the estimate changes.

**Important:** `tiktoken` counts using OpenAI-compatible encodings. It does not provide exact token counts for every other provider's models. Treat the cost output as a simple input-only estimate, not a bill prediction.

## Completion checklist

- [ ] Python 3.12+ and uv are installed.
- [ ] Dependencies installed with `uv sync`.
- [ ] Ran the CLI with `--text`.
- [ ] Ran the CLI with `--file`.
- [ ] Compared at least two encodings.
- [ ] Read the provider's current model documentation for context-window and pricing details.
- [ ] Published a short progress update on LinkedIn.

## What I learned

_Add your notes here._

## What I built / proof

_Add a sample command, output, screenshot, or demo link. Do not include secrets._

## LinkedIn post

See [`linkedin-post.md`](linkedin-post.md) for a suggested Day 1 announcement.
