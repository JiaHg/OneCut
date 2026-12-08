# OneCut (一剪团花)

[中文](README.md) | English

Say what you'd like to cut, watch a sheet of red paper fold, snip and open, then print the template and cut it yourself.

OneCut turns a sentence (or a photo) into a Chinese paper-cut medallion you can really make. It plays the folding, cutting and unfolding, then gives you a wedge-shaped cutting template and a printable PDF. Every design is checked to make sure it can be cut: once unfolded it is a single piece that holds together.

The whole app is one file, `index.html`. Nothing to install and no server to run.

## Features

- Generate a medallion from a sentence or a photo, with 2, 3, 4, 6, 8 or 12 petals and three levels of detail
- Animated fold, cut and open steps
- Cutting template and A4 printable PDF
- Gallery of 48 ready-made designs: Chinese zodiac, star signs, flowers and birds, Christmas
- Works without AI: built-in motifs are assembled from keywords
- Chinese and English interface, switched at the top right (follows your browser language by default)

## Getting started

### 1. Just open it

Download or clone this project and open `index.html` in a browser. The gallery, built-in motifs and printing all work straight away. To have an AI design the motifs, use either option below.

### 2. Use your own API

Click "AI settings" at the top right, choose "Your own key" and fill in three fields:

| Field | What to enter |
| --- | --- |
| API base URL | The base URL of an OpenAI-compatible API, usually ending in `/v1`, e.g. `https://api.openai.com/v1` |
| API key | The key from your provider. Leave it empty for a local model |
| Model | The model name from your provider |

Any service that speaks the OpenAI chat API (`/chat/completions`) will work, including a model running on your own machine (a URL starting with `http://localhost`). Uploading a photo needs a model that can read images.

**About your key:** there is no key anywhere in the code. The key you enter is kept only in your browser's local storage and is sent only to the URL you entered. On a shared computer, leave "Remember" unticked and click "Clear key" when you're done.

Some providers don't allow calls straight from a web page (the browser blocks the cross-origin request). If you see "Couldn't reach the API", try a provider that allows browser calls, or put a small proxy in front of it.

### 3. Use your tool's built-in AI

Hand the project to a coding assistant such as Claude Code or Codex and ask it to connect the page to its own AI. No key needed. The page accepts either of two hooks:

- The host provides `window.claude` (for example, publishing `index.html` as an Artifact in Claude), and the page just works.
- The host provides a function `window.OneCutAI(prompt, imageOrNull)` that returns the AI's text reply, and the page treats it as the built-in AI. Any tool can plug in this way.

See `AGENTS.md` for details.

## Project layout

```
index.html          the whole app
tools/gallery/      Python scripts that generate the gallery designs
AGENTS.md           notes for coding assistants such as Claude Code and Codex (CLAUDE.md points to it)
```

### Rebuilding the gallery

Each gallery design is composed in Python and written into `index.html`:

```
pip install shapely numpy pillow opencv-python
cd tools/gallery
python3 build.py
```

Each function in `dz.py` (zodiac), `dx.py` (star signs), `df.py` (flowers and birds) and `dc.py` (Christmas) is one design. `kit.py` holds the shared composition tools.

### Translations

Text in the code is written in Chinese first. The English lives in `const EN={...}` in `index.html`, keyed by the Chinese string.

## Credits

- Printable PDF built with [jsPDF](https://github.com/parallax/jsPDF) (MIT)
- Fonts: Noto Serif SC and Noto Sans SC (SIL OFL 1.1)
- Animal silhouettes for the zodiac and star signs are traced and simplified from Noto Color Emoji outlines (SIL OFL 1.1)

## License

MIT. See `LICENSE`.
