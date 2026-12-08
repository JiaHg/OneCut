<p align="center"><img src="docs/hero.png" alt="用一剪团花做出来的剪纸"></p>

<h1 align="center">一剪团花 · OneCut</h1>

<p align="center">说一句想剪的东西，得到一张真的能剪出来的团花。</p>

<p align="center">中文 · <a href="README.en.md">English</a></p>

---

一张红纸，折几下，剪几刀，展开就是一朵花。

一剪团花替你把最难的那步想好：剪哪里。你只要说一句话，比如「年年有余」「送给妈妈的梅花」，它就演示给你看怎么折、怎么剪、怎么展开，再给你一张照着剪的纸样。

<p align="center"><img src="docs/app-zh.png" alt="一剪团花界面" width="820"></p>

## 三步

1. **说** 想剪什么，或者从案例库里挑一张
2. **看** 红纸怎么折、怎么剪、怎么展开
3. **印** 出纸样，照着剪

每张图样都检查过：展开是完整的一片，不会散。

## 案例库

48 张现成的图样，点开就能剪：十二生肖、十二星座、花鸟吉庆、圣诞节。

## 开始用

下载本项目，用浏览器打开 `index.html`，就这样。不用安装任何东西。

案例库和打印马上能用。想让 AI 按你说的话来设计，点右上角「AI 配置」填自己的接口；或者把项目交给 Claude Code、Codex 这类工具，用它自带的 AI。

<details>
<summary>给开发者</summary>

- 整个应用只有一个文件 `index.html`，没有构建步骤。
- 「AI 配置」支持任何 OpenAI 兼容接口（`/chat/completions`）。密钥只存在使用者自己的浏览器里，代码里没有任何密钥。
- 宿主工具可以提供 `window.OneCutAI(提示词, 图片)` 作为内置 AI，详见 [AGENTS.md](AGENTS.md)。
- 案例库图样由 `tools/gallery/` 里的 Python 脚本生成：`pip install shapely numpy pillow opencv-python`，然后 `python3 build.py`。
- 致谢：[jsPDF](https://github.com/parallax/jsPDF)（MIT）；Noto Serif SC、Noto Sans SC 字体与 Noto Color Emoji 轮廓（SIL OFL 1.1）。

</details>

## 许可

[MIT](LICENSE)
