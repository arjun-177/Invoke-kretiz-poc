from login import execute_login_automation
from click_wo import main as scrape_main
import time

def main():
    if execute_login_automation():
        print("✅ Login successful")
    else:
        print("❌ Login failed")
        return
    
    # Small pause
    time.sleep(2)
    
    scrape_main()
    
    print("\n✅ Automation completed")

if __name__ == "__main__":
    main()
    input("Press Enter to exit...")
