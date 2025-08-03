import argparse
from transformers import pipeline
import requests
from bs4 import BeautifulSoup

def fetch_text_from_url(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        text = ' '.join([para.get_text() for para in paragraphs])
        return text
    except Exception as e:
        return f"Error fetching URL: {e}"

def summarize_text(text, max_length=150, min_length=40):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
    return summary[0]['summary_text']

def main():
    parser = argparse.ArgumentParser(description="Text Summarizer")
    parser.add_argument('--text', type=str, help="Text to summarize")
    parser.add_argument('--file', type=str, help="Path to text file")
    parser.add_argument('--url', type=str, help="URL to fetch text from")
    parser.add_argument('--max_length', type=int, default=150, help="Max summary length")
    parser.add_argument('--min_length', type=int, default=40, help="Min summary length")
    args = parser.parse_args()

    if args.url:
        text = fetch_text_from_url(args.url)
    elif args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        print("Please provide text, file, or URL.")
        return

    if "Error" in text:
        print(text)
        return

    summary = summarize_text(text, args.max_length, args.min_length)
    print("Summary:")
    print(summary)

if __name__ == "__main__":
    main()