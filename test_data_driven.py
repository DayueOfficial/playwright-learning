"""
数据驱动测试示例
使用 pytest 参数化实现多数据测试
"""
import pytest
from playwright.sync_api import Page, expect


# 测试数据
SEARCH_DATA = [
    ("Playwright", "自动化"),
    ("Python", "编程"),
    ("Selenium", "测试"),
]

LOGIN_DATA = [
    ("valid_user@example.com", "password123", True),
    ("invalid@example.com", "wrong", False),
    ("", "password123", False),
]


@pytest.mark.parametrize("keyword,expected_type", SEARCH_DATA)
def test_search_parameterized(page: Page, keyword: str, expected_type: str):
    """参数化搜索测试"""
    page.goto("https://www.baidu.com")

    page.locator("#kw").fill(keyword)
    page.locator("#su").click()
    page.wait_for_load_state("networkidle")

    results = page.locator(".result")
    assert results.count() > 0
    assert keyword in page.content()


@pytest.mark.parametrize("username,password,should_succeed", LOGIN_DATA)
def test_login_scenarios(page: Page, username: str, password: str, should_succeed: bool):
    """参数化登录场景测试（示例框架）"""
    page.goto("https://example.com/login")

    # 填写表单
    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.get_by_role("button", name="Login").click()

    if should_succeed:
        expect(page).to_have_url("**/dashboard")
        expect(page.get_by_text("Welcome")).to_be_visible()
    else:
        expect(page.locator(".error")).to_be_visible()


def test_search_from_csv(page: Page):
    """从 CSV 文件读取测试数据（示例）"""
    # 实际项目中可以使用 csv 模块读取
    test_cases = [
        {"query": "Python", "expected_results": True},
        {"query": "", "expected_results": False},
    ]

    for case in test_cases:
        page.goto("https://www.baidu.com")
        page.locator("#kw").fill(case["query"])
        page.locator("#su").click()

        results = page.locator(".result")
        has_results = results.count() > 0
        assert has_results == case["expected_results"]


def test_multi_browser_viewport(page: Page):
    """多视口尺寸测试"""
    viewports = [
        {"width": 1920, "height": 1080},  # 桌面
        {"width": 768, "height": 1024},   # 平板
        {"width": 375, "height": 667},    # 手机
    ]

    for vp in viewports:
        page.set_viewport_size(vp["width"], vp["height"])
        page.goto("https://www.baidu.com")
        page.screenshot(path=f"viewport-{vp['width']}x{vp['height']}.png")
