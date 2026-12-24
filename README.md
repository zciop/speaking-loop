# Speaking Loop 2.0

Learn it. Use it. Make it yours.

A multilingual personal language-learning agent focused on transfer, not memorization.

## Initial scope
Korean, English, Japanese and Mandarin; native and target languages are independent. Learner memory is shared across characters but isolated by learner and target language. Character relationships remain separate.

## Architecture
Python domain engine, SQLite persistence, provider-independent AI adapters, web UI planned. No paid API required for core tests. Voice and linguistic assessment require separate validation.

## Development
P0: language registry, memory, practice, transfer and review. P1: voice, curriculum, characters and cultural context. P2: expansion and deployment.

Run `python -m unittest discover -s tests` once the core files are present.

Status: initial prototype; not a validated language assessment product.
