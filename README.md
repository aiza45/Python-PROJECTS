# Text Summarizer

## Overview
The **Text Summarizer** is a Python-based application that generates concise summaries of text or web articles using abstractive summarization. Powered by the BART model from Hugging Face, it features a user-friendly Streamlit web interface, making it accessible for students, professionals, and researchers to summarize notes, reports, or online content efficiently.

## Features
- **Abstractive Summarization**: Generates human-like summaries using the BART model.
- **Flexible Input**: Summarizes pasted text or content from URLs via web scraping.
- **Customizable Output**: Adjustable summary length via sliders in the web app.
- **Web Interface**: Intuitive Streamlit app for easy interaction.
- **Command-Line Option**: Supports summarization via terminal for automation.

## Tech Stack
- **Python 3.13 (64-bit)**: Core programming language.
- **Hugging Face Transformers**: For the BART model (`facebook/bart-large-cnn`).
- **Streamlit**: Web interface for user interaction.
- **BeautifulSoup**: Web scraping for URL-based input.
- **PyTorch**: Backend for the Transformers model (CPU version).
- **Requests**: For fetching web content.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/text-summarizer.git
   cd text-summarizer