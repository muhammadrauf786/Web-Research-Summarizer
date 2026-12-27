# Web Research Summarizer: AI Web Research Agent

A small Python research pipeline. You supply a topic and page addresses, it fetches each page, removes scripts and styles, keeps the first 3000 characters of text per page, and asks a model for an executive summary, key findings, and a conclusion.

Full write-up: https://muhammadrauf.com/ai-web-research-agent-python-summarizer/

## Honest scope, read first

There is no search step and no citation requirement. Extraction removes only script and style elements, so navigation, footers, cookie banners and sidebars stay in the text and spend the 3000 character budget before the article body. Truncation is head only, no chunking or relevance ranking. If some pages fail they are dropped silently and the report never mentions missing sources; only total scrape failure exits with code one. Summary failures, missing package, missing key, API error, empty content, empty choices, all print as sentences under the RESEARCH REPORT banner with exit zero. Addresses are not validated: no private network block, no robots handling, no user agent, no download size or content type limit. Scraped text enters the prompt verbatim as trusted text. Duplicate addresses collapse into one entry. Model name is hardcoded and dated, dependencies unpinned. The single test mocks one scrape; in the 2026-12-27 check environment the parser package was missing and the module exited during import, so the test errored. Live model behaviour and live fetching were not verified that day; fake responses verified the pipeline.

## Features

- Fetch each supplied page with a ten second timeout
- Script and style removal, text extraction
- Source labelled prompt with executive summary, key findings, conclusion
- Total scrape failure exits nonzero

## Installation

```bash
git clone https://github.com/muhammadrauf786/Web-Research-Summarizer.git
cd Web-Research-Summarizer
pip install -r requirements.txt
python src/research_agent.py --topic "Latest advancements in Quantum Computing" --urls "https://example.com/article1" "https://example.com/article2"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer. Only scrape pages you are allowed to scrape.

## Testing

```bash
python -m unittest discover -s tests -v
```

One mocked scrape test exists. Probes on 2026-12-27 verified: menu text first in extraction, empty and 404 pages dropped, prompt capture showing exactly the first 3000 characters, missing package and empty model replies printed under the report banner, test collection error when the parser package is missing.

## Limitations

- No search, ranking, citations, dates, or disagreement handling
- Boilerplate kept, head only truncation, no chunking
- Partial source loss silent, summary errors exit zero under banner
- No address validation, robots, size, or content type limits
- Scraped text trusted in prompt, injection surface
- Hardcoded dated model, unpinned dependencies, one scrape test

## Contributing

See CONTRIBUTING.md. Extraction quality, citations, and honest failure come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
