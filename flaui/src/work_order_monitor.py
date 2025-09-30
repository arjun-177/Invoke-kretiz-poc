import sys
import os

project_root = os.path.dirname(os.path.dirname(__file__))
flaui_libs_path = os.path.join(project_root, "FlaUI", "Libs")

import clr
clr.AddReference(os.path.join(flaui_libs_path, "FlaUI.Core"))
clr.AddReference(os.path.join(flaui_libs_path, "FlaUI.UIA3"))

from FlaUI.UIA3 import UIA3Automation

def is_work_orders_page():
    try:
        automation = UIA3Automation()
        desktop = automation.GetDesktop()
        
        # Step 1: Find Protractor window
        protractor_window = None
        for window in desktop.FindAllChildren():
            window_name = str(window.Name)
            if "Protractor.Net Shop Manager" in window_name:
                protractor_window = window
                print(f"✓ Found Protractor window: {window_name}")
                break
        
        if not protractor_window:
            print("❌ Protractor window not found")
            return False
        
        # Step 2: Check inside Protractor window for "Work In Progress"
        all_children = protractor_window.FindAllDescendants()
        
        for child in all_children:
            try:
                child_name = str(child.Name)
                child_automation_id = str(child.AutomationId) if hasattr(child, 'AutomationId') else ""
                
                # Look for WorkInProgressForm or "Work In Progress"
                if ("Work In Progress" in child_name or 
                    "WorkInProgressForm" in child_automation_id or
                    "WorkInProgressForm" in child_name):
                    
                    print(f"✓ Work Orders page detected: {child_name}")
                    return True
                    
            except Exception as e:
                continue
        
        print("❌ Not on Work Orders page - different page in Protractor")
        return False
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_work_orders_page():
    """
    Test if Protractor is on Work Orders page
    """
    print("Testing Work Orders Page Detection...")
    print("=" * 40)
    
    if is_work_orders_page():
        print("\n🟢 TRUE - Protractor is on Work Orders page!")
    else:
        print("\n🔴 FALSE - Protractor is NOT on Work Orders page")

if __name__ == "__main__":
    test_work_orders_page()
