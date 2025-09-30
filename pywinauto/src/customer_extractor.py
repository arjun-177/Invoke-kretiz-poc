import keyboard
import json
from pywinauto import Application
from pywinauto.findwindows import find_windows
from datetime import datetime

class CustomerDataExtractor:
    def __init__(self):
        self.app = None
        self.window = None

    def setup_trigger(self):
        print("Press SPACE to extract customer data")
        keyboard.on_press_key('space', lambda _: self.extract())
        keyboard.wait()

    def connect_to_protractor(self):
        for handle in find_windows():
            try:
                app = Application().connect(handle=handle)
                window = app.window(handle=handle)
                if "Protractor.Net Shop Manager" in window.window_text():
                    self.app = app
                    self.window = window
                    return True
            except:
                continue
        return False

    def extract(self):
        print("\nExtracting customer data...")
        
        if not self.connect_to_protractor():
            print("Error: Protractor not found")
            return

        try:
            all_controls = self.window.descendants()
            window_rect = self.window.rectangle()
            
            labels = []
            values = []
            
            for control in all_controls:
                try:
                    text = control.window_text()
                    if text and len(text.strip()) > 1:
                        clean_text = text.encode('ascii', 'ignore').decode().strip()
                        rect = control.rectangle()
                        
                        if not clean_text.startswith('panel'):
                            x_pos = rect.left - window_rect.left
                            y_pos = rect.top - window_rect.top
                            
                            if x_pos < (window_rect.width() * 0.5):
                                labels.append({'text': clean_text, 'y': y_pos})
                            else:
                                values.append({'text': clean_text, 'y': y_pos})
                except:
                    continue

            labels.sort(key=lambda x: x['y'])
            values.sort(key=lambda x: x['y'])
            
            customer_data = {}
            
            for label_item in labels:
                label = label_item['text']
                label_y = label_item['y']
                
                closest_value = None
                min_distance = float('inf')
                
                for value_item in values:
                    distance = abs(value_item['y'] - label_y)
                    if distance < min_distance and distance < 50:
                        min_distance = distance
                        closest_value = value_item['text']
                
                if closest_value and len(label) > 2:
                    skip_words = ['progress', 'unassigned', 'categorize', 'aftermarket']
                    if not any(skip in label.lower() for skip in skip_words):
                        customer_data[label] = closest_value

            # Save to JSON
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"customer_data_{timestamp}.json"
            
            with open(filename, "w") as f:
                json.dump(customer_data, f, indent=2)
            
            print(f"Saved: {filename}")
            print(f"Extracted {len(customer_data)} fields")
            
        except Exception as e:
            print(f"Error: {str(e)}")

def main():
    print("Customer Data Extractor")
    print("Press SPACE to extract | Ctrl+C to exit")
    print("-" * 40)
    
    extractor = CustomerDataExtractor()
    try:
        extractor.setup_trigger()
    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    main()
