from playwright.sync_api import Page
from utils.logger_manager import get_logger
from utils.report_utils import highlight_screenshot_and_log
class LoginPage:

    def __init__(self, page:Page, pdf):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)  # Logger specific to this page
        self.pdf = pdf
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_btn = page.locator("#signInBtn")

    def login_positive(self,username,password):
        self.logger.info(f"Entering username: {username}")
        self.username.fill(username)
        highlight_screenshot_and_log(self.page,self.username,self.pdf,"Entered username: rahulshettyacademy")
        self.logger.info(f"Entering password: {'*' * len(password)}")
        self.password.fill(password)
        highlight_screenshot_and_log(self.page,self.username,self.pdf,"Entered password: learning") 
        self.logger.info("Clicking login button")
        highlight_screenshot_and_log(self.page,self.username,self.pdf,"Clicked login button")
        self.login_btn.click()
        