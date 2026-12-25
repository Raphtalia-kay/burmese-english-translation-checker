# burmese-english-translation-checker

A Burmese → English translator that checks its own work.
Built with Python, LangChain, LangGraph, and the Gemini API.

## How it works

1. You type a Burmese daily message.
2. The **translator** (AI) writes it in English.
3. The **checker** (AI) compares both texts. It looks for wrong meaning,
   missing words, and unnatural English. It says `good` or `not good`, with a reason.
4. If it is `not good`, the reason goes back to the translator, and it tries again.
   It stops after 3 tries.
5. You see the final English. If it is still `not good` after 3 tries,
   you also see a warning.

```mermaid
graph TD;
    START([start]) --> translate;
    translate --> check;
    check -. not good, tries < 3 .-> translate;
    check -. good, or 3 tries .-> END([end]);
```

## Setup

You need Python 3.10 or newer and a free Gemini API key from
[Google AI Studio](https://aistudio.google.com).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install langchain langgraph langchain-google-genai python-dotenv
```

Make a `.env` file in the project folder:

```
GOOGLE_API_KEY=your-key-here
```

`.env` is in `.gitignore`, so your key is never saved in git.
Check that the key loads:

```bash
python check_setup.py
```

## How to run

| Command | What it does |
|---|---|
| `python graph.py` | Translate one message. You type the Burmese. |
| `python run_tests.py` | Translate every sentence in `test_sentences.csv`, and save the results to `test_results.csv` |
| `python translator.py` | Run only the translator, with no checking |
| `python checker.py` | Run only the checker. You type the Burmese and the English. |
| `python show_graph.py` | Draw the graph to `graph.md` and `graph.html` |

## Testing with your own sentences

Put your sentences in `test_sentences.csv`, one per line:

```
burmese,my_english
ဒီနေ့ ညနေ ထမင်းစားပြီးပြီလား,Did you eat dinner this evening?
```

Then run `python run_tests.py`. The results go to `test_results.csv`, with these columns:
`burmese`, `my_english`, `ai_english`, `tries`, `verdict`, `reason`.
Each run replaces the old results file.

## Files

| File | What it is |
|---|---|
| `llm.py` | The Gemini model. All files use it. |
| `translator.py` | The translator: a LangChain chain (`prompt \| llm \| StrOutputParser()`) |
| `checker.py` | The checker: uses structured output to return `verdict` and `reason` |
| `graph.py` | The LangGraph loop: state, 2 nodes, and a conditional edge |
| `run_tests.py` | Tests many sentences from the CSV file at once |
| `show_graph.py` | Makes a Mermaid picture of the graph |
| `check_setup.py` | Checks that the API key loads |

## Model

The project uses `gemini-3.5-flash-lite` on the free tier.
`gemini-3.5-flash` was often busy (error 503), so we use the lite model for now.
To change the model, edit only `llm.py`.

## Ideas for later

- English → Burmese
- Translation styles (formal or casual)
- Saved words (a small glossary)
- A FastAPI backend and a web page
