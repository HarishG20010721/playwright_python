from playwright.sync_api import sync_playwright
from utils.logger_manager import get_logger

class BrowserManager:
    def __init__(self, headless=False, width=1920, height=1080):
        self.headless = headless
        self.width = width
        self.height = height
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self.logger = get_logger()  # Initialize logger

    def start_browser(self):
        """Launch the browser and create a page."""
        self.logger.info("Starting browser...")
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            args=["--start-maximized"]
        )
        self.context = self.browser.new_context(viewport={'width': self.width, 'height': self.height})
        self.page = self.context.new_page()
        self.logger.info("Browser started and page created")
        return self.page

    def close_browser(self):
        """Close the browser and stop Playwright."""
        self.logger.info("Closing browser...")
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        self.logger.info("Browser closed")
