# PyWinAuto Protractor Automation Suite

## What it does
- **Automated login** - Launches Protractor and handles login process
- **Navigation automation** - Clicks Work Orders tab automatically  
- **Popup handling** - Manages timezone and help popups
- **Process management** - Kills existing processes and starts fresh
- **Customer data extraction** - Extracts data using coordinate-based matching

## Project Structure
protractor-automation/
├── login.py # Complete login automation 
├── click_wo.py # Work Orders navigation automation
├── automate.py # Main orchestrator script
├── requirements.txt
└── README.md

## Requirements
pip install -r requirements.txt

## Setup
1. Install dependencies
2. Place `Protractor.Launcher.ShopManager.exe` in `exe/` folder
3. Update credentials in `login.py` if needed:

USERNAME = "Jimmy Patel"
PASSWORD = "Jimmyp"

## Usage
**Full automation (recommended):**
python automate.py

**Individual components:**
Login only
python login.py

Work Orders navigation only
python click_wo.py

