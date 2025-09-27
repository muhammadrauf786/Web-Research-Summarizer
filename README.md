# AI Web Research Agent (Web Research Summarizer)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Web Research Summarizer acts as an autonomous research agent. Given a topic and a list of URLs, the agent navigates to the pages, scrapes the text content (discarding HTML boilerplate), and feeds the aggregated data into an LLM to produce a cohesive, structured research report.

## Features
- **Automated Web Scraping:** Uses `requests` and `BeautifulSoup` to extract clean text from websites.
- **Data Truncation:** Automatically truncates extremely long articles to fit within LLM context windows.
- **AI Synthesis:** Generates a structured research summary from disparate web sources.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Pass a topic and a list of URLs to research:
```bash
python src/research_agent.py --topic "Latest advancements in Quantum Computing" --urls "https://example.com/article1" "https://example.com/article2"
```
