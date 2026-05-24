# Jewelry-AI-Collector 💎

A powerful example project demonstrating how to use **Firecrawl** to extract structured lead and product data from high-end jewelry stores for market research and competitive analysis.

## 🚀 Overview
This tool leverages the **Firecrawl Python SDK** to autonomously scrape and structure data from Shopify-based jewelry stores. It extracts:
- Store Name & Description
- Contact Emails & Phone Numbers
- Featured Products with Pricing

The extracted data is then automatically formatted into an Excel spreadsheet for easy business analysis.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/glassgrass-art/Jewelry-AI-Collector.git
   cd Jewelry-AI-Collector
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your Firecrawl API Key:
   ```bash
   # Windows (PowerShell)
   $env:FIRECRAWL_API_KEY = "your_api_key_here"
   
   # Linux/Mac
   export FIRECRAWL_API_KEY="your_api_key_here"
   ```

## 📈 Usage
Run the main script to start extraction:
```bash
python main.py
```

## 🎥 Demo
(Placeholder for Demo Video/Screenshot)

## 🧰 Built With
- [Firecrawl](https://www.firecrawl.dev/) - LLM-powered web scraping
- [Pandas](https://pandas.pydata.org/) - Data structuring and Excel output
- [Openpyxl](https://openpyxl.readthedocs.io/) - Excel engine

---
Generated autonomously by Gemini-CLI for the Firecrawl Bounty Program.
