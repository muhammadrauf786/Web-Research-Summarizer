import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None
    
try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Please install requests and beautifulsoup4: pip install requests beautifulsoup4")
    sys.exit(1)

def scrape_url(url: str) -> str:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text(separator=' ', strip=True)
        return text
    except Exception as e:
        print(f"[-] Error scraping {url}: {e}")
        return ""

def generate_research_summary(topic: str, raw_data: dict) -> str:
    if not openai:
        return "OpenAI not installed."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set."

    openai.api_key = api_key
    
    # Combine and truncate texts to avoid token limits (e.g., max 3000 chars per url)
    combined_context = ""
    for url, text in raw_data.items():
        truncated = text[:3000]
        combined_context += f"Source: {url}\nContent: {truncated}...\n\n"
        
    prompt = f"""You are a professional Research Analyst.
Topic: {topic}

I have scraped the following raw content from various sources:
{combined_context}

Based on this content, synthesize a cohesive research summary formatted in Markdown.
Include:
1. Executive Summary
2. Key Findings
3. Conclusion
"""

    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a meticulous and analytical research assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=800
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="AI Web Research Agent")
    parser.add_argument("--topic", type=str, required=True, help="Research topic")
    parser.add_argument("--urls", nargs="+", required=True, help="List of URLs to scrape")
    args = parser.parse_args()

    print(f"[*] Starting research on topic: '{args.topic}'")
    
    scraped_data = {}
    for url in args.urls:
        print(f"[*] Scraping {url}...")
        text = scrape_url(url)
        if text:
            scraped_data[url] = text
            print(f"[+] Scraped {len(text)} characters.")
            
    if not scraped_data:
        print("[-] Failed to scrape any content from the provided URLs.")
        sys.exit(1)
        
    print("[*] Generating AI research summary...")
    summary = generate_research_summary(args.topic, scraped_data)
    
    print("\n==================================================")
    print("                 RESEARCH REPORT")
    print("==================================================\n")
    print(summary)

if __name__ == "__main__":
    main()
