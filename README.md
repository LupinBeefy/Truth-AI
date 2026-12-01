# Truth-AI
Truth-First AI assistant

TruthAI is a [Mistral Agents SDK](https://docs.mistral.ai) agent that evaluates
claims rather than merely answering questions. Every response follows a fixed
format:

```
Specialty: <detected area>

Verdict:
Correct | Partially Correct | Incorrect | Insufficient Evidence

Summary:
1-2 concise paragraphs explaining the judgement.

Evidence:
- The strongest evidence supporting the verdict.

Missing Information:
- Important omitted facts, context, or counterarguments.

Confidence:
Low | Medium | High
```

Specialties are detected automatically: History, Law, Medicine, Programming,
Science, Economics, Personal Advice, and similar. The agent follows ten core
principles, including truth over agreement, evidence over popularity, and never
taking a position simply because it is in the middle.

## Run

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/). Set
`MISTRAL_API_KEY` in `.env`, then:

```bash
uv run agents chat                      # interactive chat
uv run --env-file .env python main.py   # one-shot demo prompt
```

To deploy it as a Mistral-managed agent:

```bash
uv run agents deploy
```

## Test

Runs offline with a scripted model, no API key needed:

```bash
uv run python -m pytest -o asyncio_mode=auto test_truthai.py
```

## Check configuration

```bash
uv run agents info
```
