# Robot Framework Protractor Customer Data Extractor
Automated customer data extraction from Protractor using Robot Framework and FlaUILibrary.

## What it does
- Automatically detects Protractor application
- Extracts customer data from UI elements using Robot Framework
- Saves data in clean JSON format
- Smart field labeling with dynamic mapping

## Requirements
pip install -r requirements.txt

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Open Protractor application
3. Navigate to Work Orders and click a customer
4. Run the automation

## Usage
python main.py

## ⚠️ Important Instructions
**BEFORE RUNNING:**
- Open Protractor application
- Navigate to Work Orders page
- Click on a customer to show details panel

**DO NOT:**
- Change screens during extraction
- Click anywhere during automation
- Close Protractor window while running

## How it works
1. **Detects Protractor** - Automatically checks if Protractor.exe is running
2. **Robot Framework** - Uses FlaUILibrary to interact with UI elements
3. **Smart Extraction** - Loops through labelValue and labelLabel fields
4. **Dynamic Mapping** - Creates JSON keys from labels or generates Field_X names
5. **Clean Output** - Saves formatted JSON to `src/results/customer_data.json`
