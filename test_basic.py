"""
Playwright 基础示例
涵盖：启动浏览器、页面导航、元素定位、交互、断言
"""
import pytest
from playwright.sync_api import Page, expect


def test_basic_navigation(page: Page):
    """基础导航示例"""
    # 访问页面
    page.goto("https://playwright.dev")

    # 验证标题
    expect(page).to_have_title("Playwright")

    # 验证 URL
    expect(page).to_have_url("https://playwright.dev/")


def test_element_interaction(page: Page):
    """元素交互示例"""
    page.goto("https://playwright.dev")

    # 点击链接
    page.get_by_role("link", name="Get started").click()

    # 验证导航
    expect(page).to_have_url("https://playwright.dev/docs/intro")


def test_form_input(page: Page):
    """表单输入示例"""
    # 使用百度搜索作为示例
    page.goto("https://www.baidu.com")

    # 输入搜索词
    search_input = page.locator("#kw")
    search_input.fill("Playwright 测试")

    # 点击搜索按钮
    page.locator("#su").click()

    # 等待搜索结果
    page.wait_for_load_state("networkidle")

    # 验证搜索结果存在
    results = page.locator(".result")
    expect(results.first).to_be_visible()


def test_multiple_pages(page: Page):
    """多标签页示例"""
    page.goto("https://playwright.dev")

    # 获取原始页面
    original_page = page

    # 打开新页面
    new_page = page.context.new_page()
    new_page.goto("https://www.baidu.com")

    # 切换回原始页面
    original_page.bring_to_front()

    # 验证原始页面仍然可用
    expect(original_page).to_have_url("https://playwright.dev/")


def test_screenshot(page: Page):
    """截图示例"""
    page.goto("https://playwright.dev")

    # 整页截图
    page.screenshot(path="screenshot-full.png", full_page=True)

    # 元素截图
    hero_section = page.locator(".hero")
    hero_section.screenshot(path="screenshot-element.png")
