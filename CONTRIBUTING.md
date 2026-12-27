# Contributing

Thanks for your interest in Web Research Summarizer.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for extraction, citation, or fetch safety changes.
- Reports must cite sources and name missing sources.
- Summary failure must exit nonzero, never under the report banner.
- Validate addresses and respect robots rules.
- Add tests with fake responses. Never commit API keys.
