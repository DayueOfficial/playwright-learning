# Playwright 学习指南

## 学习路径

### 阶段一：基础概念 (1-2天)
- 理解 Playwright 是什么：现代端到端测试框架
- 核心概念：Browser、Context、Page
- 选择器基础：CSS、XPath、Text、Role

### 阶段二：基础操作 (2-3天)
- 元素定位和交互（点击、输入、悬停）
- 等待机制（显式等待、隐式等待）
- 断言和验证

### 阶段三：进阶功能 (3-5天)
- 浏览器上下文和代理
- 多标签页和多窗口
- 文件上传下载
- 网络拦截和 Mock
- 移动端测试

### 阶段四：实战应用 (持续)
- Page Object Model 设计模式
- 测试数据管理
- 并发测试
- CI/CD 集成

## 安装

```bash
# 安装 Python 依赖
pip install pytest-playwright

# 安装浏览器
playwright install
```

## 运行测试

```bash
# 运行所有测试
pytest

# 运行特定文件
pytest test_basic.py

# 查看 UI 模式（推荐学习时使用）
pytest test_basic.py --headed

# 调试模式
pytest test_basic.py --tracing=retain
```

## 学习资源
- 官方文档：https://playwright.dev/python/
- 录制工具：`playwright codegen`

## 更新日志
- 2026-04-24: 创建项目，添加基础和进阶测试示例
