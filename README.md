# HueFetch

[HueFetch](https://huefetch.com/) is a free color picker and palette generator from True North Technology.
Use it in your browser at [huefetch.com](https://huefetch.com/) or connect an AI agent through the Model Context Protocol (MCP).

Ask your agent to read a color from a screenshot, a public website or a specific pixel.
HueFetch measures the color on your computer. Your agent receives the result.

## Try it

1. Save [the sample image](https://huefetch.com/subscribe.png) as `subscribe.png` in a dedicated folder.
2. Install HueFetch and choose that folder.
3. Ask your agent, “What is the background color of the Subscribe button in subscribe.png?”

HueFetch finds the button by its visible label. The sample returns **`#1163C6`**.

## Install

Use the [installer at huefetch.com](https://huefetch.com/) for Claude Code or Codex.
Select **Install for AI** and choose your client. The installer includes a sample image and the English text reader.

For a client that supports MCPB 0.4 and the uv runtime, download the [HueFetch bundle](https://github.com/True-North-Technology/huefetch/releases/download/v1.1.0/huefetch-1.1.0.mcpb).
Open the file in your client and choose a dedicated image folder.
Use macOS or Linux on arm64 or x86_64.
The first launch downloads Python dependencies and Chromium. Linux also needs the [system libraries for Chromium](https://playwright.dev/python/docs/browsers).
If your client starts only the entry point, HueFetch uses the bundled examples.
Use the website installer to enable the optional photo models.

The official MCP Registry name is `com.huefetch/huefetch`. This local server uses standard input and output.

## Ask for a color

| Request | Tool |
| --- | --- |
| Find the background color of a named button in a screenshot or on a public page. | `element_color` |
| Read the exact color of a pixel at x and y. | `sample_color` |
| Extract seven colors from an image and export CSS variables. | `extract_palette` |
| Make a triadic palette from `#8563FF`. | `generate_palette` |
| Check the contrast of white text on `#2369A0`. | `contrast_pair` |
| Match measurements to a design token in `tokens.json`. | `match_token` |
| Compare text contrast across themes in `tokens.json`. | `check_text_contrast` |
| Estimate the colors of an object with the optional photo models. | `object_color` |

Use exact pixels for individual points. Palettes group similar colors.
For website checks, HueFetch reads computed CSS in an isolated browser.
Overlays, gradients and transparency can affect the visible color. Use a screenshot to check the rendered result.
If two controls have the same label, specify which one you want.

## Protect your files

Choose a folder that contains only approved PNG, JPEG or WebP images and an optional `tokens.json`.
Use a lossless 8-bit PNG for exact screenshot samples.
Keep each image under 20 MiB and 16 million pixels.
HueFetch reads files directly inside that folder. It does not upload images to a HueFetch server.
Your AI client receives tool results and controls how it handles them.
Use public HTTPS links without credentials or private query parameters.

## Optional usage sharing

The setting **Share successful tool calls** starts off. Leave it off to keep usage local.
When you enable it, HueFetch sends the tool name, version, and two random codes after a successful call.
One code identifies this installation. The other prevents duplicate counts.
HueFetch excludes files, names, URLs, prompts, color values, and results.
HueFetch clears coded activity older than 60 days on the next measured visit, tool report or report refresh.
Disable the setting and restart your client to stop sharing.
The website installer uses the optional `--share-usage` flag. See `SETUP.md` in the ZIP for removal instructions.

## Verify the release

Compare the bundle with [SHA256SUMS](https://github.com/True-North-Technology/huefetch/releases/download/v1.1.0/SHA256SUMS).
Run `python3 build.py` with Python 3.12 or newer to rebuild the bundle from the published installer.
The script checks the installer checksum and copies only the listed files into the bundle.
Read [server.json](server.json) for the package URL, transport and SHA-256 digest.
