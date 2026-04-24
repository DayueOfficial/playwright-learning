# Playwright 学习检查清单

## 阶段一：基础概念 ☐
- [ ] 理解 Browser、Context、Page 的关系
- [ ] 掌握基本选择器（CSS、Text、Role）
- [ ] 理解同步和异步 API 的区别
- [ ] 学会使用 Inspector 调试工具

## 阶段二：基础操作 ☐
- [ ] 元素定位（get_by_、locator）
- [ ] 基本交互（click、fill、type、hover）
- [ ] 等待机制（wait_for、wait_for_selector）
- [ ] 断言（expect、assert）

## 阶段三：进阶功能 ☐
- [ ] 页面对象模型（POM）设计
- [ ] 数据驱动测试
- [ ] 网络拦截和 Mock
- [ ] 文件上传下载
- [ ] 移动端模拟
- [ ] 多标签页处理

## 阶段四：实战技能 ☐
- [ ] 编写完整的测试套件
- [ ] CI/CD 集成
- [ ] 测试报告配置
- [ ] 性能测试集成

## 推荐练习项目
1. **百度搜索自动化** - 练习基础操作
2. **电商网站测试** - 练习复杂场景
3. **表单验证测试** - 练习数据驱动
4. **API 测试** - 练习网络请求

## 学习提示
- 使用 `playwright codegen` 快速生成代码
- 使用 `pytest --ui-mode` 可视化调试
- 使用 `--tracing=retain` 失败时保留追踪
- 多看官方文档的示例代码
