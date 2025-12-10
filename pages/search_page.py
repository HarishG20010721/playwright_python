from playwright.sync_api import Page

class SearchPage:

    def __init__(self,page:Page):
        self.page = page
        self.search_input_bar = page.locator("#APjFqb")
        

    def search(self,search_item):
        self.search_input_bar.click()
        self.search_input_bar.fill(search_item)
        self.page.keyboard.press("Enter")