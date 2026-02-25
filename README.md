# Space Coast Logistics Orchestrator

**An AI-Orchestrated, Self-Maintaining Data Pipeline**

## Development and Transparency
This project was engineered and iterated using the Antigravity Agentic IDE. By leveraging AI-assisted orchestration, the development lifecycle was compressed, resulting in a robust, automated pipeline that tracks maritime activity and economic indicators in real-time.

## Features and Automation-First Architecture
This system is a hands-off logistics tool designed to run without human intervention:

* **Scheduled Execution**: Utilizes Windows Task Scheduler to trigger the pipeline daily at 9:00 AM.
* **Intelligent Catch-up**: Configured to execute immediately if a scheduled run is missed due to system downtime or sleep mode.
* **Automated GitHub Sync**: The pipeline automatically stages, commits, and pushes new data to GitHub via a custom batch runner, maintaining a live, public-facing portfolio.

## Core Functions
* **Maritime Tracking**: Automated monitoring of vessel arrivals and status at Port Canaveral.
* **Fuel Price Integration**: Real-time ingestion of Florida diesel pricing to monitor regional logistics cost fluctuations.
* **Data Correlation**: Pipeline logic aligns maritime activity with fuel cost fluctuations into a centralized logistics_data.csv file.

## Business Impact
By replacing manual data checks with this automated orchestrator, logistics firms can:
* **Eliminate Human Error**: Automated collection ensures 100% consistency in port logs and price tracking.
* **Predictive Costing**: Aligning incoming cargo with current fuel rates to accurately estimate land-based transportation overhead.

## Technical Stack
* **Orchestration**: Antigravity Agentic IDE (AI-assisted logic and batch automation).
* **Core Logic**: Python.
* **Libraries**: BeautifulSoup, Requests (Web Scraping); Pandas (Planned for analysis).
* **Database**: CSV-based historical logging for easy ingestion into Excel or Power BI.


