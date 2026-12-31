---
title: "`prefers-reduced-motion` CSS media feature"
description: "原始资料存档"
---

[原始资料目录](../index.md)

- 原始链接：[访问原站](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- **[直接阅读完整原文（Markdown 文本）](original.txt)** · 5,730 字节
- 作者/贡献者：MDN Web Docs contributors
- 固定版本：[原始版本](https://github.com/mdn/content/blob/7dedd04d31588c45a0b4bf296122ee7cea947592/files/en-us/web/css/reference/at-rules/@media/prefers-reduced-motion/index.md) · `7dedd04d31588c45a0b4bf296122ee7cea947592`
- 许可：[CC-BY-SA-2.5（正文；代码示例适用 LICENSE 中分别注明的条款）](https://github.com/mdn/content/blob/7dedd04d31588c45a0b4bf296122ee7cea947592/LICENSE.md)
- 归档日期：2026-12-31
- SHA-256：`4343254c473317e5bd4b2e76867cd602584958bcc22d6760de7046766049452f`
- 完整度：原始 Markdown 文件字节完整保留；未复制图片、视频及外部链接目标。
- [原仓库完整许可证](LICENSE.txt)

## 摘要与关联知识

- [交互式知识讲解：设计与工程原则](../../design/interactive-visual-essays.md)：Sam Rose 长串推文与可见评论的实践指南

## 原文阅读版

以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。


&gt; [!WARNING]
&gt; An embedded example at the bottom of this page has a scaling movement that may be problematic for some readers. Readers with vestibular motion disorders may wish to enable the reduce motion feature on their device before viewing the animation.

The **`prefers-reduced-motion`** [CSS](https://github.com/en-US/docs/Web/CSS) [media feature](https://github.com/en-US/docs/Web/CSS/Reference/At-rules/@media#media_features) is used to detect if a user has enabled a setting on their device to minimize the amount of non-essential motion. The setting is used to convey to the browser on the device that the user prefers an interface that removes, reduces, or replaces motion-based animations.

Such animations can trigger discomfort for those with [vestibular motion disorders](https://www.a11yproject.com/posts/understanding-vestibular-disorders/). Animations such as scaling or panning large objects can be vestibular motion triggers.

## Syntax

- `no-preference`
  - : Indicates that a user has made no preference known on the device. This keyword value evaluates as false.
- `reduce`
  - : Indicates that a user has enabled the setting on their device for reduced motion. The `reduce` keyword value evaluates as true; therefore, `@media (prefers-reduced-motion)` is equivalent to `@media (prefers-reduced-motion: reduce)`.

## User preferences

Use the following settings to honor the `reduce` request:

- In GTK/GNOME: Settings &gt; Accessibility &gt; Seeing &gt; turn on "Reduced animation".
  - In older versions of GNOME, GNOME Tweaks &gt; General tab (or Appearance, depending on version) &gt; Animations is turned off.
  - Alternatively, add `gtk-enable-animations = false` to the `[Settings]` block of [the GTK 3 configuration file](https://wiki.archlinux.org/title/GTK#Configuration).
  - Additionally, try running `gsettings set org.gnome.desktop.interface enable-animations false` to make Firefox (and other programs relying on GTK version 4) respect the `reduce` setting.

- In Plasma/KDE: System Settings &gt; Workspace Behavior &gt; General Behavior &gt; set "Animation speed" to "Instant".
  - Alternatively, add `AnimationDurationFactor=0` to the `[KDE]` block of `~/.config/kdeglobals`.
  - Or just run `kwriteconfig6 --key AnimationDurationFactor 0` in your terminal.
- In Windows 10: Settings &gt; Ease of Access &gt; Display &gt; Show animations in Windows.
- In Windows 11: Settings &gt; Accessibility &gt; Visual Effects &gt; Animation Effects.
- In macOS up to 15 (Sequoia): System Settings &gt; Accessibility &gt; Display &gt; Reduce motion.
- In macOS 26 (Tahoe) onwards: System Settings &gt; Accessibility &gt; Motion &gt; Reduce motion.
- In iOS: Settings &gt; Accessibility &gt; Motion.
- In Android 9+: Settings &gt; Accessibility &gt; Remove animations.
- In Firefox `about:config`: Add a number preference called `ui.prefersReducedMotion` and set its value to either `0` for full animation or to `1` to indicate a preference for reduced motion. Changes to this preference take effect immediately.

## Examples

This example uses a scaling animation to demonstrate `prefers-reduced-motion`. If you enable the setting for reducing motion in the accessibility preferences on your device, the `prefers-reduced-motion` media query will detect your preference and the CSS within the reduced motion rules, with the same [specificity](https://github.com/en-US/docs/Web/CSS/Guides/Cascade/Specificity) but coming later in the [CSS source order](https://github.com/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts#source_order), will take precedence. As a result, the [animation](https://github.com/en-US/docs/Web/CSS/Guides/Animations/Using) on the box will tone down to the `dissolve` animation, which is a more muted animation that is not a vestibular motion trigger.

### Toning down the animation scaling

#### HTML

```html
<div class="animation">animated box</div>
```

#### CSS

```css
.animation {
  animation: pulse 1s linear infinite both;
  background-color: purple;
}

/* Tone down the animation to avoid vestibular motion triggers. */
@media (prefers-reduced-motion: reduce) {
  .animation {
    animation: dissolve 4s linear infinite both;
    background-color: green;
    text-decoration: overline;
  }
}
```

```text
.animation {
  color: white;
  font: 1.2em sans-serif;
  width: 10em;
  padding: 1em;
  border-radius: 1em;
  text-align: center;
}

@keyframes pulse {
  0% {
    transform: scale(1);
  }
  25% {
    transform: scale(0.9);
  }
  50% {
    transform: scale(1);
  }
  75% {
    transform: scale(1.1);
  }
  100% {
    transform: scale(1);
  }
}

@keyframes dissolve {
  0% {
    opacity: 1;
  }
  50% {
    opacity: 0.3;
  }
  100% {
    opacity: 1;
  }
}
```

#### Result

{{EmbedLiveSample("Toning down the animation scaling")}}

You can enable the setting for reducing motion on [your device](#user_preferences) to view the change in animation scaling. This example uses the background color and the line over the text to visually highlight when the keyframe animation switches in response to the setting being enabled or disabled.

## Specifications

{{Specifications}}

## Browser compatibility

{{Compat}}

## See also

- {{HTTPHeader("Sec-CH-Prefers-Reduced-Motion")}} HTTP Header [User Agent Client Hint](https://github.com/en-US/docs/Web/HTTP/Guides/Client_hints#user_agent_client_hints)
- [An introduction to the reduced motion media query](https://css-tricks.com/introduction-reduced-motion-media-query/) on CSS-Tricks (2019)
- [Responsive design for motion](https://webkit.org/blog/7551/responsive-design-for-motion/) on WebKit Blog (2017)
