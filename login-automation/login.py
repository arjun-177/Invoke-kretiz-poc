from pywinauto import Application
from pywinauto.findwindows import find_windows
import time
import os
import psutil


class ProtractorAutoLogin:
    def __init__(self):
        self.app = None
        self.window = None
    
    def cleanup_and_start(self, exe_path):
        # Kill existing processes
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                if 'protractor' in proc.info['name'].lower():
                    proc.kill()
            except:
                continue
        time.sleep(2)
        
        # Start app
        try:
            self.app = Application().start(exe_path)
            time.sleep(5)
            return True
        except:
            return False
    
    def find_and_connect_login(self):
        for _ in range(5):
            time.sleep(2)
            for handle in find_windows():
                try:
                    temp_app = Application().connect(handle=handle)
                    window = temp_app.window(handle=handle)
                    title = window.window_text()
                    
                    if title and "Log On - Krietz Auto Repair, Inc." in title:
                        self.app = temp_app
                        self.window = window
                        return True
                except:
                    continue
        return False
    
    def perform_login(self, username, password):
        try:
            # Enter username
            for method in [
                lambda: self.window.child_window(auto_id="textUserName"),
                lambda: self.window.child_window(auto_id="textUserName_EmbeddableTextBox")
            ]:
                try:
                    field = method()
                    if field.exists():
                        field.click()
                        time.sleep(0.3)
                        field.type_keys("^a")
                        field.type_keys(username, with_spaces=True)
                        break
                except:
                    continue
            
            # Enter password
            for method in [
                lambda: self.window.child_window(auto_id="textPassword"),
                lambda: self.window.child_window(auto_id="textPassword_EmbeddableTextBox")
            ]:
                try:
                    field = method()
                    if field.exists():
                        field.click()
                        time.sleep(0.3)
                        field.type_keys("^a")
                        field.type_keys(password)
                        break
                except:
                    continue
            
            # Click OK
            try:
                button = self.window.child_window(auto_id="buttonOK")
                if button.exists():
                    button.click()
                    time.sleep(3)
                    return True
            except:
                return False
        except:
            return False
    
    def handle_post_login_popups(self):
        time.sleep(2)
        self._close_timezone_popup()
        time.sleep(2)
        self._close_help_popup()
        return True
    
    def _close_timezone_popup(self):
        for handle in find_windows():
            try:
                temp_app = Application().connect(handle=handle)
                window = temp_app.window(handle=handle)
                title = window.window_text()
                
                if title and "Time Zone Difference Detected" in title:
                    # click ok
                    try:
                        ok_btn = window.child_window(auto_id="buttonOK")
                        if ok_btn.exists():
                            ok_btn.click()
                            print("Timezone popup closed")
                            return True
                    except:
                        # Fallback: Enter key
                        window.type_keys("{ENTER}")
                        print("Timezone popup closed")
                        return True
            except:
                continue
        return True
    
    def _close_help_popup(self):
        for handle in find_windows():
            try:
                temp_app = Application().connect(handle=handle)
                window = temp_app.window(handle=handle)
                title = window.window_text()
                
                if (title and "Krietz Auto Repair" in title and "Log On" not in title):
                    print(f"Found Help popup: '{title}'")
                    # click ok
                    try:
                        close_btn = window.child_window(auto_id="buttonClose")
                        if close_btn.exists():
                            close_btn.click()
                            print("Help popup closed using AutoIt buttonClose")
                            return True
                    except Exception as e:
                        print(f"AutoIt buttonClose failed: {e}")
                        return False              
            except:
                continue
        return True
    
    def is_already_logged_in(self):
        for handle in find_windows():
            try:
                temp_app = Application().connect(handle=handle)
                window = temp_app.window(handle=handle)
                title = window.window_text()
                if title and "Protractor.Net Shop Manager" in title:
                    return True
            except:
                continue
        return False


def execute_login_automation():
    # Configuration
    USERNAME = "Jimmy Patel"
    PASSWORD = "Jimmyp"
    EXE_PATH = ("../exe/Protractor.Launcher.ShopManager.exe" 
               if os.path.basename(os.getcwd()) == "src" 
               else "exe/Protractor.Launcher.ShopManager.exe")
    
    print("Protractor Login Automation System")
    print("=" * 40)
    
    if not os.path.exists(EXE_PATH):
        print("ERROR: Executable not found")
        return False
    
    automator = ProtractorAutoLogin()

    if automator.is_already_logged_in():
        print("Application already running - login not required")
        return True
    
    workflow = [
        ("Starting application", lambda: automator.cleanup_and_start(EXE_PATH)),
        ("Connecting to login", lambda: automator.find_and_connect_login()),
        ("Performing login", lambda: automator.perform_login(USERNAME, PASSWORD)),
        ("Handling popups", lambda: automator.handle_post_login_popups())
    ]
    
    for step_name, step_function in workflow:
        print(f"Executing: {step_name}...")
        if not step_function():
            print(f"FAILED: {step_name}")
            return False
        print(f"SUCCESS: {step_name}")
    
    print("\n" + "=" * 40)
    print("LOGIN AUTOMATION COMPLETED SUCCESSFULLY")
    print("Protractor Shop Manager is ready for use")
    print("=" * 40)
    return True


if __name__ == "__main__":
    success = execute_login_automation()
    if not success:
        print("Automation failed")
    input("Press Enter to exit...")
