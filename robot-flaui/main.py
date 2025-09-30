import keyboard
import subprocess
import os
import glob
import time
import psutil

def check_protractor_running():
    protractor_processes = [
        'Protractor.Client.ShopManager.exe',
        'Protractor.Launcher.ShopManager.exe'
    ]
    
    for process in psutil.process_iter(['name']):
        if process.info['name'] in protractor_processes:
            print(f"✅ Protractor detected: {process.info['name']}")
            return True
    
    print("❌ Protractor application not detected!")
    return False

def run_robot_automation():
    if not check_protractor_running():
        print("💡 Please open Protractor first, then press SPACE again.")
        return
    
    print("✅ All checks passed! Starting extraction...")
    
    result = subprocess.run([
        'robot', '--outputdir', 'src/results', '--log', 'NONE',
        '--report', 'NONE', '--output', 'NONE', 'src/extract_customer.robot'
    ])
    
    time.sleep(1)
    
    # Cleanup
    for file in glob.glob('src/results/test_*.png') + glob.glob('src/results/*.robot'):
        try: os.remove(file)
        except: pass
    
    if result.returncode == 0:
        print("✅ Automation completed successfully!")
        try:
            with open('src/results/customer_data.json', 'r') as f:
                import json
                data = json.load(f)
                print(f"📋 Extracted {len(data)} customer fields!")
        except:
            print("📋 Extraction completed!")
    else:
        print("❌ Automation failed. Please check Protractor and try again.")

print("Press SPACE to extract customer data...")
keyboard.on_press_key('space', lambda _: run_robot_automation())
keyboard.wait()
