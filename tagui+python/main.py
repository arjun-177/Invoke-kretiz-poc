import tagui as t
from pynput import keyboard
import pyautogui
import time
import os
import json

# Coordinates
SCROLLBAR_X = 1911
SCROLL_TOP_Y = 245
SCROLL_BOTTOM_Y = 755
PANEL_X1, PANEL_Y1, PANEL_X2, PANEL_Y2 = 778, 265, 1884, 971

counter = 0

def extract():
    global counter
    counter += 1
    print(f"Extracting customer {counter}...")
    
    os.makedirs('data/screenshots', exist_ok=True)
    t.init(visual_automation=True, chrome_browser=False)
    
    all_data = []
    
    # Reset to top and capture
    pyautogui.click(SCROLLBAR_X, SCROLL_TOP_Y)
    time.sleep(1)
    all_data.append(capture(counter, "top"))
    
    # Scroll 5 steps and capture
    step_size = (SCROLL_BOTTOM_Y - SCROLL_TOP_Y) // 5
    for step in range(1, 6):
        pyautogui.dragTo(SCROLLBAR_X, SCROLL_TOP_Y + (step * step_size), duration=0.5)
        time.sleep(1.5)
        all_data.append(capture(counter, f"step_{step}"))
    
    # Final bottom capture
    pyautogui.dragTo(SCROLLBAR_X, SCROLL_BOTTOM_Y, duration=0.5)
    time.sleep(1.5)
    all_data.append(capture(counter, "bottom"))
    
    # Process and save
    if any(all_data):
        text = combine(all_data)
        save(text, to_json(text))
    
    t.close()

def capture(counter, suffix):
    screenshot = pyautogui.screenshot(region=(PANEL_X1, PANEL_Y1, PANEL_X2 - PANEL_X1, PANEL_Y2 - PANEL_Y1))
    path = f'data/screenshots/panel_{counter}_{suffix}.png'
    screenshot.save(path)
    
    text = t.read(path)
    if text and len(text.strip()) > 5:
        return '\n'.join([line.strip() for line in text.split('\n') 
                         if line.strip() and len(line.strip()) > 1 
                         and not line.startswith(('—', '*')) and 'Unassigned' not in line])
    return None

def combine(data_list):
    all_lines = []
    for data in data_list:
        if data:
            all_lines.extend([line.strip() for line in data.split('\n') if line.strip() and len(line.strip()) > 2])
    
    # Remove duplicates
    unique = []
    seen = set()
    for line in all_lines:
        norm = line.lower().replace(' ', '')
        if norm not in seen:
            seen.add(norm)
            unique.append(line)
    
    return '\n'.join(unique)

def to_json(text):
    json_obj = {}
    for line in text.split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            json_obj[key.strip().replace(' ', '_')] = value.strip()
        else:
            words = line.split()[:2]
            key = '_'.join([w.lower() for w in words if w.isalpha()])
            if key:
                json_obj[key] = line
    return json_obj

def save(text, json_data):
    os.makedirs('data', exist_ok=True)
    
    # Save text
    with open("data/customers_data.txt", 'a', encoding='utf-8') as f:
        f.write(text + "\n" + "="*50 + "\n\n")
    
    # Save JSON
    try:
        with open("data/customers.json", 'r', encoding='utf-8') as f:
            customers = json.load(f)
    except:
        customers = []
    
    customers.append(json_data)
    
    with open("data/customers.json", 'w', encoding='utf-8') as f:
        json.dump(customers, f, indent=2, ensure_ascii=False)
    
    print("✓ Saved")
    print(text)
    print("-" * 30)

def on_press(key):
    if key == keyboard.Key.caps_lock:
        extract()
    elif key == keyboard.Key.esc:
        return False

# Start
print("Customer Data Extraction")
print("CAPS LOCK = Extract | ESC = Exit")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
