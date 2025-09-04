# Windsurf Proj1 MCP Test - Semantic Kernel Demo

## 📋 Description

This is a demonstration project showcasing the integration of Semantic Kernel with web scraping capabilities. It provides a simple example of how to combine AI-powered semantic understanding with data extraction from web sources using Python.

## ✨ Features

- **Web Scraping**: Extract data from web pages using BeautifulSoup and requests
- **Semantic Kernel Integration**: Leverage AI capabilities for processing scraped data
- **Command-line Interface**: Easy-to-use CLI for running the demo
- **Error Handling**: Robust error handling for web requests and parsing

## 🚀 Installation

### Prerequisites
- Python 3.13 or higher
- uv package manager (recommended)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/anirban1592/windsurf-proj1-mcp-test.git
   cd windsurf-proj1-mcp-test
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Set up environment** (if needed)
   - Copy `.env.example` to `.env` and configure any required API keys

## 📖 Usage

Run the main scraping script:

```bash
python main.py
```

The script will:
1. Scrape information from Google
2. Display the page title and meta description
3. Show the number of links found on the page

## 📦 Dependencies

- **semantic-kernel** (>= 1.35.3) - AI framework for building intelligent applications
- **requests** (>= 2.31.0) - HTTP library for making web requests
- **beautifulsoup4** (>= 4.12.0) - HTML and XML parsing library

## 🔧 Project Structure

```
windsurf-proj1-mcp-test/
├── main.py              # Main scraping script
├── pyproject.toml       # Project configuration and dependencies
├── README.md           # This file
├── .env                # Environment variables (not in repo)
├── .gitignore          # Git ignore rules
├── .python-version     # Python version specification
└── uv.lock            # Dependency lock file
```

## ⚠️ Disclaimer

This project is for educational purposes only. Web scraping should be done responsibly and in accordance with the terms of service of the websites being scraped. Google's terms of service prohibit automated scraping.

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Open issues for bugs or feature requests
- Submit pull requests with improvements
- Share your ideas for extending the project

## 📄 License

This project is open source. Please check the license file for details.

---

*Built with ❤️ using Semantic Kernel and Windsurf*