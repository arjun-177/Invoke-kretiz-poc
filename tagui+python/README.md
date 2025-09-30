# Protractor Customer Data Extractor

## What it does
- Automatically scrolls through right panel in Protractor
- Extracts customer data
- Removes duplicate entries
- Saves data in TXT and JSON formats

## Requirements
pip install -r requirements.txt


## Setup
1. Install dependencies
2. Open Protractor application
3. Click on any customer in WO to show right panel
4. Run the script


**Controls:**
- **CAPS LOCK** = Extract current customer data
- **ESC** = Exit program


## ⚠️ Important Instructions
**DO NOT:**
- Change screens during automation
- Click anywhere during extraction process
- Minimize or move Protractor window
- Use mouse/keyboard while automation is running

**KEEP:**
- Protractor window open and visible
- Focus on Protractor window when extracting


## How it works
1. Resets scrollbar to top position
2. Takes screenshots at 5 different scroll positions
3. Uses TagUI to extract text from each screenshot
4. Removes duplicate lines intelligently
5. Saves combined data in both TXT and JSON formats



## Output Files
- `data/customers_data.txt` - Clean text format
- `data/customers.json` - JSON array format
- `data/screenshots/` - Debug screenshots



