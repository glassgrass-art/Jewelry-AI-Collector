import os
from firecrawl import FirecrawlApp
import pandas as pd
import json

def main():
    # Initialize the FirecrawlApp with your API Key
    # Get your API key from https://www.firecrawl.dev/
    api_key = os.getenv('FIRECRAWL_API_KEY')
    if not api_key:
        print("Please set the FIRECRAWL_API_KEY environment variable.")
        return

    app = FirecrawlApp(api_key=api_key)

    # Example: Scraping a jewelry store for product and contact info
    url = 'https://www.vrai.com'  # High-end jewelry example
    print(f"Scraping {url} for jewelry insights...")

    # Using Firecrawl's powerful scrape endpoint
    # We specify what we want to extract using LLM-powered extraction
    params = {
        'formats': ['json'],
        'jsonOptions': {
            'schema': {
                'type': 'object',
                'properties': {
                    'store_name': {'type': 'string'},
                    'description': {'type': 'string'},
                    'primary_email': {'type': 'string'},
                    'phone_number': {'type': 'string'},
                    'featured_products': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'properties': {
                                'name': {'type': 'string'},
                                'price': {'type': 'string'}
                            }
                        }
                    }
                },
                'required': ['store_name', 'featured_products']
            }
        }
    }

    try:
        result = app.scrape_url(url, params=params)
        
        if result and 'json' in result:
            data = result['json']
            print("\n--- Extracted Data ---")
            print(json.dumps(data, indent=2))
            
            # Save to Excel (mimicking the project workflow)
            df = pd.DataFrame(data['featured_products'])
            df['Store'] = data['store_name']
            df['Contact'] = data.get('primary_email', 'N/A')
            
            output_file = 'jewelry_extraction_result.xlsx'
            df.to_excel(output_file, index=False)
            print(f"\nSuccess! Data saved to {output_file}")
        else:
            print("Failed to extract structured data.")
            
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    main()
