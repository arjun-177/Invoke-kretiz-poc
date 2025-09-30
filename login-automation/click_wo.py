from pywinauto import Application, mouse
from pywinauto.findwindows import find_windows
import time

class WorkOrderScraper:
    def __init__(self):
        self.app = None
        self.main_window = None
        
    def connect_to_protractor(self):
        for handle in find_windows():
            try:
                temp_app = Application().connect(handle=handle)
                window = temp_app.window(handle=handle)
                title = window.window_text()
                
                if title and "Protractor.Net Shop Manager" in title:
                    self.app = temp_app
                    self.main_window = window
                    print("✅ Connected to Protractor")
                    return True
            except:
                continue
        print("❌ Protractor not found")
        return False
    
    def focus_window(self):
        try:
            self.main_window.set_focus()
            self.main_window.maximize()
            time.sleep(1)
            return True
        except:
            return False
    
    def click_work_orders(self):
        try:
            window_rect = self.main_window.rectangle()

            work_orders_x = window_rect.left + 102  # Exact X
            work_orders_y = window_rect.top + 84    # Exact Y 
            
            print(f"🎯 Window rectangle: {window_rect}")
            print(f"🎯 Clicking Work Orders at: ({work_orders_x}, {work_orders_y})")
            
            mouse.click(coords=(work_orders_x, work_orders_y))
            time.sleep(2)
            print("✅ Work Orders clicked")
            return True
            
        except Exception as e:
            print(f"❌ Click failed: {e}")
            return False

def main():
    scraper = WorkOrderScraper()
    
    if not scraper.connect_to_protractor():
        return False
    
    scraper.focus_window()
    
    if scraper.click_work_orders():
        print("✅ Work Orders navigation completed")
        return True
    else:
        return False

if __name__ == "__main__":
    main()
    input("Press Enter to exit...")
