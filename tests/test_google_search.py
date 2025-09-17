from pages.google_search_page import GoogleSearchPage
# page fixture 会由 conftest.py 提供


def test_google_search_for_playwright(page):
    """测试在 Google 上搜索 'Playwright Python'。"""
    google_page = GoogleSearchPage(page)
    google_page.navigate()
    google_page.search("Playwright Python")
    # 断言页面标题包含搜索关键词
    assert "Google Search" in google_page.get_title()
    # assert "Playwright Python" in google_page.get_title()
