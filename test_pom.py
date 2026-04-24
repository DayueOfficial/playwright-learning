"""
Page Object Model (POM) 设计模式示例
POM 是自动化测试的最佳实践，将页面元素和操作封装成类
"""
import pytest
from playwright.sync_api import Page, expect


class BaiduHomePage:
    """百度首页 Page Object"""

    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator("#kw")
        self.search_button = page.locator("#su")
        self.search_results = page.locator(".result")

    def goto(self):
        """访问首页"""
        self.page.goto("https://www.baidu.com")

    def search(self, keyword: str):
        """执行搜索"""
        self.search_input.fill(keyword)
        self.search_button.click()
        self.page.wait_for_load_state("networkidle")

    def get_result_count(self) -> int:
        """获取结果数量"""
        return self.search_results.count()


class PlaywrightDocsPage:
    """Playwright 文档页面 Page Object"""

    def __init__(self, page: Page):
        self.page = page
        self.get_started_button = page.get_by_role("link", name="Get started")
        self.search_input = page.locator('input[placeholder="Search docs"]')
        self.doc_sections = page.locator("nav li a")

    def goto(self):
        """访问文档首页"""
        self.page.goto("https://playwright.dev")

    def navigate_to_intro(self):
        """导航到入门页面"""
        self.get_started_button.click()

    def search_docs(self, query: str):
        """搜索文档"""
        self.search_input.fill(query)
        self.page.keyboard.press("Enter")

    def get_doc_sections(self):
        """获取文档章节列表"""
        return self.doc_sections.all_text_contents()


# ==================== 测试用例 ====================

def test_baidu_search_with_pom(page: Page):
    """使用 POM 模式测试百度搜索"""
    # 创建 Page Object 实例
    home = BaiduHomePage(page)

    # 执行操作
    home.goto()
    home.search("Python 自动化测试")

    # 验证结果
    assert home.get_result_count() > 0


def test_playwright_docs_with_pom(page: Page):
    """使用 POM 模式测试 Playwright 文档"""
    docs = PlaywrightDocsPage(page)

    # 导航并操作
    docs.goto()
    docs.navigate_to_intro()

    # 验证页面状态
    expect(page).to_have_url("**/docs/intro")

    # 搜索文档
    docs.search_docs("locator")

    # 验证搜索功能
    expect(docs.search_input).to_have_value("locator")


def test_multiple_pages_pom(page: Page):
    """多页面 POM 测试"""
    baidu = BaiduHomePage(page)
    playwright = PlaywrightDocsPage(page)

    # 在百度搜索
    baidu.goto()
    baidu.search("Playwright")

    # 切换到 Playwright 文档
    playwright.goto()
    playwright.navigate_to_intro()

    # 验证两个页面都正常
    expect(playwright.get_started_button).to_be_visible()
