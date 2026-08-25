# Language Intent Router

An interpretable language router that extracts signal words, scores intents, and shows why a message was routed to a queue.

## Why this exists

A human-reviewable NLP workflow instead of an opaque label. The interface is intentionally small: a reviewer can enter a realistic input, run the workflow, and see the decision boundary or evidence trail instead of reading a marketing claim.

## Product flow

`normalize → score → route → explain`. The browser demo is self-contained and does not require API keys, a hosted database, or a hidden backend.

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m http.server 4173
```

Open `http://127.0.0.1:4173`. Run the smoke test with `pytest -q`.

## Architecture

The UI is a responsive semantic HTML surface with a small browser-side inference/workflow module. Inputs are validated before the result is rendered. The output panel includes the signals a reviewer needs to understand the decision. No user image or text leaves the browser.

## Evaluation and failure behavior

The demo uses deterministic fixtures so its behavior can be tested repeatedly. Unsupported questions, invalid JSON, missing images, and non-allow-listed tools fail visibly rather than being silently converted into an answer.

## Limitations

This is a focused portfolio product, not a claim of production model quality. The next serious step would connect the interface to versioned data, add a CI evaluation set, and instrument real traffic with privacy-aware telemetry.

## Project structure

```text
17-language-intent-router/
├── index.html
├── tests/test_smoke.py
├── requirements.txt
└── .gitignore
```

## Live demo

The verified live demo is available at [17-language-intent-router](https://viyom-public-ml-demo-static-p7rc1fd77-viyom1.vercel.app/17-language-intent-router/). The portfolio landing page is available at [https://viyom-public-ml-demo-static-p7rc1fd77-viyom1.vercel.app](https://viyom-public-ml-demo-static-p7rc1fd77-viyom1.vercel.app/).
