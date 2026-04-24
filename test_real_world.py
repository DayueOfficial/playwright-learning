"""
真实场景测试示例
演示常见的 Web 测试场景
"""
import pytest
from playwright.sync_api import Page, expect


def test_electronics_site_search(page: Page):
    """电商网站搜索流程（示例）"""
    # 1. 访问首页
    page.goto("https://www.example-shop.com")

    # 2. 搜索商品
    page.get_by_placeholder("搜索商品").fill("iPhone")
    page.get_by_role("button", name="搜索").click()

    # 3. 等待结果加载
    page.wait_for_selector(".product-card")

    # 4. 验证搜索结果
    results = page.locator(".product-card")
    expect(results.first).to_be_visible()
    expect(results).to_have_count(10, timeout=10000)

    # 5. 点击第一个商品
    results.first.click()

    # 6. 验证商品详情页
    expect(page).to_have_url("**/product/*")
    expect(page.locator("h1.product-title")).to_be_visible()


def test_user_registration_flow(page: Page):
    """用户注册流程（示例）"""
    page.goto("https://www.example.com/register")

    # 填写注册表单
    page.fill("#email", f"test{page.guid}@example.com")
    page.fill("#password", "SecurePassword123!")
    page.fill("#confirm-password", "SecurePassword123!")
    page.check("#terms")

    # 提交表单
    page.click("button[type='submit']")

    # 验证注册成功
    expect(page).to_have_url("**/welcome")
    expect(page.get_by_text("注册成功")).to_be_visible()


def test_add_to_cart(page: Page):
    """添加购物车流程（示例）"""
    page.goto("https://www.example-shop.com")

    # 添加商品到购物车
    page.get_by_role("button", name="加入购物车").first.click()

    # 验证购物车提示
    cart_badge = page.locator(".cart-badge")
    expect(cart_badge).to_have_text("1")

    # 打开购物车
    page.click(".cart-icon")

    # 验证购物车内容
    expect(page.locator(".cart-item")).to_have_count(1)


def test_form_validation(page: Page):
    """表单验证测试（示例）"""
    page.goto("https://www.example.com/contact")

    # 提交空表单
    page.click("button[type='submit']")

    # 验证错误提示
    expect(page.locator("#email-error")).to_be_visible()
    expect(page.locator("#message-error")).to_be_visible()

    # 填写错误格式的邮箱
    page.fill("#email", "invalid-email")
    page.click("button[type='submit']")

    # 验证邮箱格式错误
    expect(page.locator("#email-error")).to_contain_text("请输入有效的邮箱地址")


def test_drag_and_drop(page: Page):
    """拖拽操作测试（示例）"""
    page.goto("https://www.example.com/drag-drop")

    # 执行拖拽
    source = page.locator("#draggable")
    target = page.locator("#droppable")

    source.drag_to(target)

    # 验证拖拽结果
    expect(target).to_have_class("dropped")


def test_dynamic_content(page: Page):
    """动态内容加载测试（示例）"""
    page.goto("https://www.example.com/news")

    # 等待内容动态加载
    page.wait_for_function("document.querySelectorAll('.news-item').length > 0")

    # 验证内容存在
    news_items = page.locator(".news-item")
    expect(news_items).to_have_count(5)

    # 无限滚动测试
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    page.wait_for_function("document.querySelectorAll('.news-item').length > 10")
    expect(news_items).to_have_count(15)


def test_performance_timing(page: Page):
    """性能测试示例"""
    page.goto("https://www.example.com")

    # 获取性能指标
    metrics = page.evaluate("""
    () => {
        const perfData = performance.getEntriesByType('navigation')[0];
        return {
            domContentLoaded: Math.round(perfData.domContentLoadedEventEnd - perfData.domContentLoadedEventStart),
            loadComplete: Math.round(perfData.loadEventEnd - perfData.loadEventStart),
            totalTime: Math.round(perfData.loadEventEnd)
        };
    }
    """)

    # 断言性能指标
    assert metrics["totalTime"] < 3000, "页面加载时间超过3秒"
    assert metrics["domContentLoaded"] < 1000, "DOM 加载时间超过1秒"

    print(f"性能指标: {metrics}")
