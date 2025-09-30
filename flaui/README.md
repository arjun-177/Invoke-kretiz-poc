# FlaUI Protractor Customer Data Extractor

## Requirements
pip install -r requirements.txt


## Setup
1. Install dependencies
2. Open Protractor application
3. Navigate to Work Orders and click a customer
4. Run the script

## Usage
cd src
**Check if on Work Orders page:**
python work_order_monitor.py
**Extract customer data:**
python customer_data_extraction.py

**Controls:**
- **SPACE** = Extract current customer data
- **Ctrl+C** = Exit program

## Output Files
- `data/customer_data_TIMESTAMP.json` - JSON format
- `data/customer_data_TIMESTAMP.txt` - Text format

## How it works
1. Detects Protractor window automatically
2. Extracts data from UI elements using FlaUI
3. Saves data with timestamp in data folder
