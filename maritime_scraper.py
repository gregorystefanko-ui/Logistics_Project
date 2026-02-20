import requests  # pyre-ignore[21]
from bs4 import BeautifulSoup  # pyre-ignore[21]
import logging
from typing import List, Dict

logging.basicConfig(level=logging.INFO, format='%(message)s')

def scrape_ship_arrivals() -> List[Dict[str, str]]:
    """Scrapes ship arrivals from VesselFinder and returns a list of dictionaries."""
    url = "https://www.vesselfinder.com/ports/USPCV001"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                      'AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
        'Referer': 'https://www.vesselfinder.com/'
    }
    
    arrivals_data: List[Dict[str, str]] = []

    try:
        logging.info("Fetching maritime data from VesselFinder...")
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        
        tables = soup.find_all('table')
        
        if not tables:
            logging.warning("No tables found on the VesselFinder port page.")
            return arrivals_data

        for table in tables:
            headers_row = table.find('thead')
            if not headers_row:
                continue
                
            header_cells = headers_row.find_all('th')
            header_texts = [h.get_text(strip=True).lower() for h in header_cells]
            
            if any('vessel' in h for h in header_texts) and any('time' in h or 'eta' in h or 'arrived' in h for h in header_texts):
                tbody = table.find('tbody')
                if not tbody:
                    continue
                
                for row in tbody.find_all('tr'):
                    cols = row.find_all('td')
                    if not cols:
                        continue
                    
                    time_val = cols[0].get_text(separator=' ', strip=True)
                    
                    vessel_name = "Unknown"
                    if len(cols) > 1:
                        vessel_element = cols[1].find('a')
                        if vessel_element:
                            name_divs = cols[1].find_all('div')
                            if len(name_divs) >= 2:
                                vessel_name = name_divs[0].get_text(strip=True)
                            else:
                                vessel_name = vessel_element.get_text(separator=' ', strip=True)
                        else:
                            vessel_name = cols[1].get_text(separator=' ', strip=True)

                    status = "Expected/Arrived" # Default status
                    
                    arrivals_data.append({
                        "Ship Name": vessel_name,
                        "Arrival Time": time_val,
                        "Status": status
                    })

    except requests.exceptions.RequestException as e:
        logging.error("Failed to fetch data from VesselFinder: %s", e)
    except Exception as e:
        logging.error("An unexpected error occurred: %s", e)

    return arrivals_data

if __name__ == "__main__":
    for ship in scrape_ship_arrivals():
        print(ship)
