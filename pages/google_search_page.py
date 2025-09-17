from playwright.sync_api import Page

class GoogleSearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator("textarea[name='q']")
        # 注意：Google 搜索按钮的定位器可能会变化，这里使用回车键更稳定
        # self.search_button = page.locator("input[name='btnK']")

    def navigate(self):
        """导航到 Google 搜索页面。"""
        self.page.goto("https://www.google.com")

    def search(self, text: str):
        """在搜索框中输入文本并执行搜索。"""
        self.search_input.fill(text)
        self.search_input.press("Enter") # 按下回车键执行搜索

    def get_title(self):
        """获取当前页面的标题。"""
        return self.page.title()
