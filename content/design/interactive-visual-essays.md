---
title: "交互式知识讲解：设计与工程原则"
description: "Sam Rose 长串推文与可见评论的实践指南"
kind: "practice"
tags: ["UX", "可视化", "Web性能"]
category: "design"
updated: "2026-12-31"
sources: ["https://x.com/samwho/status/2138314134546440269", "https://teapawt.net/samwho/status/2138314134546440269", "https://samwho.dev/", "https://motion.dev/magazine/web-animation-performance-tier-list", "https://kciter.so/posts/the-expensive-main-thread/en/", "https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API", "https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API", "https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion"]
---

## 1. 让交互服务理解
- 交互是观察因果关系的工具，不是展示技术。先用具体例子搭建直觉，再让读者改变变量，最后推导一般规律。
- 让读者自己决定何时开始、暂停、重置；不强迫跟随自动动画。
- 默认画面已经表达核心概念，即使读者不操作也有收获。这是评论区的重要补充。

## 2. 不要无谓占用主线程
浏览器渲染经历样式计算、布局、绘制、合成；触发较早步骤往往增加后续工作。动画应优先采用 transform、opacity 与 CSS 或 Web Animations API。避免 JS 每帧改 DOM。

| 用途 | 优先工具 |
| --- | --- |
| 淡入、位移、缩放 | CSS / Web Animations API |
| 几何示意、流程图 | HTML / SVG |
| 像素级绘制、大量粒子 | Canvas |
| 计算密集 | Web Worker |
| 逐帧绘图 | requestAnimationFrame / OffscreenCanvas |

不能把 CSS 等同于 GPU 加速，也不要绝对禁止 requestAnimationFrame；用实际渲染数据判断。

## 3. Canvas 与可见性
修改 canvas.width 或 height 会清空画布，应立即重绘；按 devicePixelRatio 配置像素尺寸，处理缩放和跨屏 DPI 变化，必要时监听 matchMedia。离屏组件通过 IntersectionObserver 暂停无意义工作。计算或绘制可视情况移到 Worker。

## 4. 移动端体验
- 为图形预留稳定尺寸（例如 aspect-ratio），交互不引发无关布局跳动。
- 图形下方放控件，避免手指遮挡观察区域。
- 合理设置 touch-action，保留页面滚动和必要缩放；按钮可用 manipulation 避免意外双击放大。
- setPointerCapture 保持拖动过程，让指针离开小控件时仍能操作。

## 5. 可访问性
评论补充：尊重 prefers-reduced-motion，提供静态初始画面或主动播放按钮。检查色觉障碍、低对比、模糊视力、屏幕阅读器、键盘操作和焦点可见性。不能只靠颜色表达状态。

## 6. 验收
检查 Paint Flashing、真实设备交互延迟和帧渲染情况；DevTools 本身可能影响 FPS，因此不以单一帧率判断。优先利用原生 Web 平台，只有确有需要时引入大型依赖。

建议验收：初始画面可读、所有控件可操作、手机滚动正常、无意外跳动、离屏暂停、低动态偏好可用。可见评论还提议将规范整理成 Agent Skill，并讨论 HyperFrames；视频渲染框架不能替代交互教学设计。

本笔记覆盖可读取的主帖与技术评论，并非证明已读到所有不可见回复。

## 公开来源

- [Sam Rose 原帖](https://x.com/samwho/status/2138314134546440269)
- [公开讨论串](https://teapawt.net/samwho/status/2138314134546440269)
- [作者作品集](https://samwho.dev/)
- [Web 动画性能分级](https://motion.dev/magazine/web-animation-performance-tier-list)
- [浏览器主线程](https://kciter.so/posts/the-expensive-main-thread/en/)
- [IntersectionObserver](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Web Worker](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)
- [减少动态效果](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

## 相关主题

- [程序化视频：从代码到教学动画](programmatic-video.md)
- [AI 界面的设计审查与验收](ui-design-review.md)
- [AI Tutor：评价教学过程而非仅答案](../education/ai-tutor-evaluation.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Sam Rose：交互式知识讲解（X 原帖）](../sources/reference-5760b0717e3c/index.md) · 仅登记来源
- [Sam Rose 交互式讲解讨论串（公开镜像）](../sources/reference-c98128b2351b/index.md) · 仅登记来源
- [Sam Rose 作品集](../sources/reference-507d287c2250/index.md) · 仅登记来源
- [Web Animation Performance Tier List](../sources/reference-424662718957/index.md) · 仅登记来源
- [The Expensive Main Thread](../sources/reference-d240490cb339/index.md) · 仅登记来源
- [Intersection Observer API](../sources/mdn-intersection-observer/index.md) · 已保存原文
- [Web Workers API](../sources/mdn-web-workers/index.md) · 已保存原文
- [`prefers-reduced-motion` CSS media feature](../sources/mdn-reduced-motion/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
