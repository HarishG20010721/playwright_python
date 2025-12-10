
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.pdf_report import PDFReport
from utils.report_utils import highlight_screenshot_and_log
from utils.browser_manager import BrowserManager
from pages.login_page import LoginPage
from pages.home_page import HomePage

import time

def login():
    pdf = PDFReport("Login_Test_Report.pdf")
    pdf.add_title("Login Test Report")
    manager = BrowserManager()
    page = manager.start_browser()
    manager.logger.info("Navigating to login page [https://rahulshettyacademy.com/loginpagePractise/]")
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    print("Login test")
    login_page = LoginPage(page,pdf)
    home_page = HomePage(page,pdf)
    login_page.login_positive("rahulshettyacademy","learning")
    home_page.nav_bar_header_is_visible()
    manager.close_browser()
    pdf.save()
        

if __name__ == "__main__":
    
    if len(sys.argv) < 2:
        print("Usage: python test.py <method_name>")
        sys.exit(1)

    method_name = sys.argv[1]

    # Dynamically check if the method exists in the current module
    current_module = sys.modules[__name__]
    if hasattr(current_module, method_name):
        method = getattr(current_module, method_name)
        method()  # Call the method dynamically
    else:
        print(f"Method '{method_name}' not found in {__file__}")
