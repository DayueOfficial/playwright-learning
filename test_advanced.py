"""
Playwright 进阶示例
涵盖：等待机制、网络拦截、文件操作、移动端模拟
"""
import pytest
from playwright.sync_api import Page, expect, Route


def test_wait_strategies(page: Page):
    """等待策略示例"""
    page.goto("https://playwright.dev")

    # 方式1：等待元素可见
    get_started = page.get_by_role("link", name="Get started")
    get_started.wait_for(state="visible")
    expect(get_started).to_be_visible()

    # 方式2：等待网络空闲
    page.goto("https://example.com")
    page.wait_for_load_state("networkidle")

    # 方式3：等待特定请求
    with page.expect_response("**/api/**") as response_info:
        page.get_by_role("button", name="Load").click()
    response = response_info.value
    assert response.status == 200


def test_network_mocking(page: Page):
    """网络拦截和 Mock 示例"""
    def handle_route(route: Route):
        # 修改 API 响应
        route.fulfill(
            status=200,
            content_type="application/json",
            body='{"message": "Mocked response"}'
        )

    page.route("**/api/**", handle_route)
    page.goto("https://example.com")


def test_file_operations(page: Page, tmp_path):
    """文件操作示例"""
    # 创建临时文件
    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello Playwright")

    # 文件上传示例（需要配合具体页面）
    # file_input.set_input_files(str(test_file))

    # 文件下载示例
    with page.expect_download() as download_info:
        page.get_by_role("link", name="Download").click()
    download = download_info.value
    download.save_as(tmp_path / "downloaded.txt")


def test_mobile_emulation(page: Page):
    """移动端模拟"""
    # 使用预设移动设备
    iphone = page.context.devices["iPhone 13"]
    context = page.context
    context.set_default_user_agent(iphone["user_agent"])
    context.set_default_viewport_size(iphone["viewport"]["width"], iphone["viewport"]["height"])

    page.goto("https://www.baidu.com")
    page.screenshot(path="mobile-view.png")


def test_console_errors(page: Page):
    """控制台错误监听"""
    errors = []

    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

    page.goto("https://example.com")

    # 断言没有控制台错误
    assert len(errors) == 0, f"发现控制台错误: {errors}"


def test_api_testing(page: Page):
    """API 测试（使用 Playwright 的 APIRequestContext）"""
    api_context = page.request

    # GET 请求
    response = api_context.get("https://jsonplaceholder.typicode.com/posts/1")
    data = response.json()
    assert response.status == 200
    assert data["userId"] == 1

    # POST 请求
    post_response = api_context.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={"title": "Test", "body": "Test body", "userId": 1}
    )
    assert post_response.status == 201


def test_retry_on_failure(page: Page):
    """重试机制示例"""
    max_retries = 3
    retry_count = 0

    def attempt_action():
        nonlocal retry_count
        try:
            page.goto("https://example.com")
            element = page.locator("h1")
            expect(element).to_be_visible(timeout=5000)
        except AssertionError:
            retry_count += 1
            if retry_count < max_retries:
                page.reload()
                attempt_action()
            else:
                raise

    attempt_action()
