import csv
import logging
from datetime import datetime
from maritime_scraper import scrape_ship_arrivals  # pyre-ignore[21]
from fuel_scraper import scrape_florida_diesel_price  # pyre-ignore[21]

logging.basicConfig(level=logging.INFO, format='%(message)s')

def run_orchestrator():
    logging.info("Starting Space Coast Logistics Orchestrator...")
    
    # 1. Scrape Maritime Data
    logging.info("\n--- Phase 1: Gathering Maritime Data ---")
    arrivals = scrape_ship_arrivals()
    logging.info("Gathered %d expected/arrived vessels.", len(arrivals))

    # 2. Scrape Fuel Data
    logging.info("\n--- Phase 2: Gathering Fuel Data ---")
    diesel_price_str = scrape_florida_diesel_price()
    
    if diesel_price_str:
        logging.info("Current FL Diesel Average: %s", diesel_price_str)
    else:
        logging.warning("Failed to retrieve diesel price. Will record as 'Unknown'.")
        diesel_price_str = "Unknown"

    # 3. Correlate and Save Data
    logging.info("\n--- Phase 3: Correlating Data to CSV ---")
    
    output_filename = "logistics_data.csv"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(output_filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Write Header
            writer.writerow(["Timestamp", "Vessel Name", "Vessel ETA/Arrival", "Vessel Status", "FL Diesel Price Avg"])
            
            if not arrivals:
                # If no vessels, still record the fuel price at this timestamp
                writer.writerow([timestamp, "No Vessels Found", "N/A", "N/A", diesel_price_str])
            else:
                for vessel in arrivals:
                    writer.writerow([
                        timestamp,
                        vessel["Ship Name"],
                        vessel["Arrival Time"],
                        vessel["Status"],
                        diesel_price_str
                    ])
                    
        logging.info("Successfully saved %d records to %s.", max(1, len(arrivals)), output_filename)

    except Exception as e:
        logging.error("Failed to write to %s: %s", output_filename, e)

if __name__ == "__main__":
    run_orchestrator()
