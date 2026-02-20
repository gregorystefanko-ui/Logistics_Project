# Space Coast Logistics Orchestrator

## Overview

The **Space Coast Logistics Orchestrator** is a robust Python-based data pipeline engineered to track and correlate maritime and fuel data. Specifically, it monitors ship arrivals at **Port Canaveral** and cross-references this activity with **Florida diesel fuel prices**. 

By integrating these two critical data streams, the orchestrator provides valuable insights into regional supply chain dynamics and logistics costs along the Space Coast.

## Features

- **Maritime Tracking**: Automated monitoring of vessel arrivals at Port Canaveral.
- **Fuel Price Integration**: Real-time or batch ingestion of Florida diesel pricing data.
- **Data Correlation**: Advanced pipeline logic to align maritime activity with fuel cost fluctuations.

## Business Impact

By combining real-time ship arrivals with current fuel pricing, this pipeline enables logistics companies to:
- **Predict Shipping Costs**: Better estimate land-based transportation costs for incoming cargo.
- **Automate Data Checks**: Replace manual checking of port schedules and fuel averages with an automated orchestrator, saving time and reducing human error.

## Technical Stack

- **Python**: Core scripting and orchestration language.
- **BeautifulSoup**: Web scraping for both port arrival tables and fuel price values.
- **Pandas**: (Planned) Data processing and analysis of the integrated CSV pipelines.
- **Requests**: Handling HTTP requests for web scraping.

## Development Environment

This project was built and iterated using the **Antigravity Agentic IDE**, leveraging AI-assisted coding to accelerate the data pipeline's creation and orchestration.
