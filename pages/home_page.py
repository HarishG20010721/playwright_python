from playwright.sync_api import Page

from utils.report_utils import highlight_screenshot_and_log

class HomePage:

    def __init__(self,page:Page,pdf):
        self.page = page
        self.pdf = pdf
        self.nav_bar_heading = page.locator("text='ProtoCommerce'")

    def nav_bar_header_is_visible(self):
        self.nav_bar_heading.is_visible()
        highlight_screenshot_and_log(self.page,self.nav_bar_heading,self.pdf,"header ProtoCommerce is visible on screen")