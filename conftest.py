import pytest
from playwright.sync_api import Page, sync_playwright


@pytest.fixture(scope="session")
def browser():
    """提供一个 Playwright 浏览器实例，会话结束后关闭。"""
    with sync_playwright() as p:
        # 可以根据需要选择不同的浏览器，例如 p.firefox 或 p.webkit
        # headless=True 表示无头模式运行，False 表示显示浏览器界面
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    """为每个测试函数提供一个新的 Playwright 页面实例。"""
    page = browser.new_page()
    yield page
    page.close()
