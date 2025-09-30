import sys
import os
import keyboard
import json
from datetime import datetime

project_root = os.path.dirname(os.path.dirname(__file__))
flaui_libs_path = os.path.join(project_root, "FlaUI", "Libs")

import clr #Common Language Runtime
clr.AddReference(os.path.join(flaui_libs_path, "FlaUI.Core"))
clr.AddReference(os.path.join(flaui_libs_path, "FlaUI.UIA3"))

from FlaUI.UIA3 import UIA3Automation

def extract_customer_data():
    
    automation = UIA3Automation()
    desktop = automation.GetDesktop()
    
    window = None
    for w in desktop.FindAllChildren():
        if "Protractor.Net Shop Manager" in str(w.Name):
            if len(w.FindAllDescendants()) > 100: #check data is there
                window = w
                break
    
    if not window:
        return None
    
    # Find elements
    all_descendants = window.FindAllDescendants()
    labelvalue_elements = []
    labellabel_elements = []
    
    for elem in all_descendants:
        try:
            automation_id = str(elem.AutomationId)
            control_type = str(elem.ControlType)
            
            if control_type == "Edit":
                if automation_id == "labelValue":
                    labelvalue_elements.append(elem)
                elif automation_id == "labelLabel":
                    labellabel_elements.append(elem)
        except:
            continue
    
    # Sort by Y position
    labelvalue_elements.sort(key=lambda x: x.BoundingRectangle.Y)
    labellabel_elements.sort(key=lambda x: x.BoundingRectangle.Y)
    
    # Extract text
    def get_text(elem):
        try:
            if elem.Patterns.Value.IsSupported:
                value = str(elem.Patterns.Value.Pattern.Value).strip()
                if value and len(value) > 0:
                    return value
        except:
            pass
        return ""
    
    # Separator detection
    def is_separator(text):
        if not text:
            return False
        separator_indicators = ["- - -", "&edsp;", "----"]
        for indicator in separator_indicators:
            if indicator in text:
                return True
        dash_count = text.count('-')
        space_count = text.count(' ')
        if dash_count > 3 and (dash_count + space_count) > len(text) * 0.6:
            return True
        return False
    
    # Remove index [0] from both arrays
    if len(labelvalue_elements) > 0:
        labelvalue_elements = labelvalue_elements[1:]
    if len(labellabel_elements) > 0:
        labellabel_elements = labellabel_elements[1:]
    
    clean_values = []
    clean_labels = []
    
    # Process values
    for elem in labelvalue_elements:
        value_text = get_text(elem)
        if value_text and not is_separator(value_text):
            clean_values.append(value_text)
    
    # Process labels
    for elem in labellabel_elements:
        label_text = get_text(elem)
        if (label_text and 
            not is_separator(label_text) and 
            not label_text.startswith("<img")):
            clean_labels.append(label_text)
    

    customer_data = {}
    
    # Add Progress
    if clean_values:
        customer_data["Progress"] = clean_values[0]
        remaining_values = clean_values[1:]
    else:
        remaining_values = []
    
    # Pairing
    for i in range(len(clean_labels)):
        label = clean_labels[i]
        if i < len(remaining_values):
            value = remaining_values[i]
        else:
            value = ""
        customer_data[label] = value
    
    # Add extra values without labels
    if len(remaining_values) > len(clean_labels):
        for i in range(len(clean_labels), len(remaining_values)):
            field_name = f"Extra_Field_{i+1}"
            customer_data[field_name] = remaining_values[i]
    
    return customer_data


def save_to_data_folder(customer_data):
    data_folder = "data"
    if not os.path.exists(data_folder):
        os.makedirs(data_folder)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save json
    json_filename = os.path.join(data_folder, f"customer_data_{timestamp}.json")
    with open(json_filename, "w", encoding='utf-8') as f:
        json.dump(customer_data, f, indent=2, ensure_ascii=False)
    
    # Save txt
    txt_filename = os.path.join(data_folder, f"customer_data_{timestamp}.txt")
    with open(txt_filename, "w", encoding='utf-8') as f:
        f.write("CUSTOMER DATA\n")
        f.write("=" * 30 + "\n")
        f.write(f"Extracted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for label, value in customer_data.items():
            if len(value) > 80:
                f.write(f"{label}:\n{value}\n\n")
            else:
                f.write(f"{label:<20} : {value}\n")
        
        f.write(f"\nTotal Fields: {len(customer_data)}\n")
    
    return json_filename, txt_filename

def run_production_extraction():

    customer_data = extract_customer_data()
    
    if customer_data:
        json_file, txt_file = save_to_data_folder(customer_data)
        print(f"✅ {len(customer_data)} fields → {os.path.basename(json_file)}")
    else:
        print("❌ Protractor not found")

# Main
if __name__ == "__main__":
    print("Customer Data Extractor")
    print("Press SPACE to extract")
    keyboard.on_press_key('space', lambda _: run_production_extraction())
    keyboard.wait()
