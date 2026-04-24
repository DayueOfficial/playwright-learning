"""
Pytest 配置文件
定义 fixtures、钩子、测试配置
"""
import pytest
from playwright.sync_api import Browser, BrowserContext, Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """配置浏览器上下文"""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True,  # 忽略 HTTPS 证书错误
        # "locale": "zh-CN",  # 设置语言
        # "timezone_id": "Asia/Shanghai",  # 设置时区
    }


@pytest.fixture
def page(page: Page):
    """页面前置和后置操作"""
    # 测试前：设置默认超时
    page.set_default_timeout(30000)
    page.set_default_navigation_timeout(30000)

    yield page

    # 测试后：截图（仅失败时）
    # if hasattr(page, "test_failed"):
    #     page.screenshot(path=f"failed-{page.test_name}.png", full_page=True)


@pytest.fixture
def authenticated_page(browser: Browser):
    """创建已登录的页面（示例）"""
    context = browser.new_context()
    page = context.new_page()

    # 执行登录操作
    page.goto("https://example.com/login")
    page.fill("#username", "test_user")
    page.fill("#password", "test_password")
    page.click("button[type='submit']")
    page.wait_for_url("**/dashboard")

    yield page

    # 清理
    context.close()


# ========== pytest 配置 ==========

def pytest_configure(config):
    """pytest 配置钩子"""
    config.addinivalue_line("markers", "slow: 标记慢速测试")
    config.addinivalue_line("markers", "api: 标记 API 测试")
    config.addinivalue_line("markers", "ui: 标记 UI 测试")


def pytest_collection_modifyitems(config, items):
    """收集测试后修改（按标记排序等）"""
    # 将 slow 测试放到最后
    items.sort(key=lambda x: 1 if x.get_closest_marker("slow") else 0)
