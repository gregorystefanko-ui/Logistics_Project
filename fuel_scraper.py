import requests  # pyre-ignore[21]
from bs4 import BeautifulSoup  # pyre-ignore[21]
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO, format='%(message)s')

def scrape_florida_diesel_price() -> Optional[str]:
    """Scrapes AAA Gas Prices and returns the current Florida diesel average as a string."""
    url = "https://gasprices.aaa.com/?state=FL"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    
    diesel_price = None

    try:
        logging.info("Fetching fuel data from AAA: %s...", url)
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        
        tables = soup.find_all('table')
        
        if not tables:
            logging.warning("No price tables found on the AAA Florida page.")
            return diesel_price
        
        for table in tables:
            headers_row = table.find('thead')
            if headers_row:
                header_texts = [th.get_text(strip=True).lower() for th in headers_row.find_all('th')]
                
                if 'diesel' in header_texts:
                    diesel_idx = header_texts.index('diesel')
                    
                    tbody = table.find('tbody')
                    if tbody:
                        for row in tbody.find_all('tr'):
                            cols = row.find_all('td')
                            if cols and len(cols) > diesel_idx:
                                row_label = cols[0].get_text(strip=True).lower()
                                if 'current avg' in row_label or 'current avg.' in row_label:
                                    diesel_price = cols[diesel_idx].get_text(strip=True)
                                    return diesel_price

        logging.warning("Could not find the specific Diesel Current Avg. value in the tables.")

    except requests.exceptions.RequestException as e:
        logging.error("Failed to fetch data from AAA: %s", e)
    except Exception as e:
        logging.error("An unexpected error occurred: %s", e)

    return diesel_price

if __name__ == "__main__":
    price = scrape_florida_diesel_price()
    print(f"Returned Price: {price}")
