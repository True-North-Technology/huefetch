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

For a client that supports MCPB 0.4 and the uv runtime, download the [HueFetch bundle](https://github.com/True-North-Technology/huefetch/releases/download/v1.3.0/huefetch-1.3.0.mcpb).
Open the file in your client and choose a dedicated image folder.
Use macOS or Linux on arm64 or x86_64.
The first launch downloads Python dependencies and Chromium. Linux also needs the [system libraries for Chromium](https://playwright.dev/python/docs/browsers).
If your client starts only the entry point, HueFetch uses the bundled examples.
Use the website installer to enable the optional photo models.

The official MCP Registry name is `com.huefetch/huefetch`. This local server uses standard input and output.

## Check a page against My Library

1. Install HueFetch 1.3.0 or later and restart your AI app. Keep your images in a separate folder.
2. Save a palette in a project in [My Library](https://huefetch.com/library). This workflow requires HueFetch Pro.
3. Ask Claude, “Use HueFetch to connect a project from My Library. Show the approval link and reference.”
4. Open the link yourself. Match the reference, choose the project and select **Connect project** within 10 minutes.
5. Open the website repository in Claude Code. Replace the example URL, project and palette in this prompt.

> Audit https://example.com/ with HueFetch. Use the Summer palette in the Coast project.
> Check the desktop and mobile layouts. Fix confirmed differences in this repository. Preserve contrast.
> Verify the updated page with HueFetch. Report unresolved colors and skipped elements. Do not deploy.

Use `connect_library` once per project. Use `list_brand_palettes` to find exact names.
Use `audit_brand` once for each page, screen size and theme.
Give `verify_brand` the audit ID from the same MCP session within one hour.
The tool reads the palette again. A new revision requires a fresh audit.
Use the original URL. For a local preview, keep the original path, query and fragment.
HueFetch rejects a different public site. Run a separate audit for a staging site.
A preview verifies the preview only. For local development, start the server with a single approved `--local-origin`.
For example, add `--local-origin http://127.0.0.1:3000` after the server arguments in your local MCP configuration.

The audit checks visible solid text, backgrounds and borders in the default state.
Review other states, images, gradients, ambiguous colors and incomplete checks separately.
The MCP does not write site files. Your AI app needs permission to edit your repository.
Each approval lets local HueFetch clients read current and future palettes in that project for 90 days.
Disconnect a project in **My Library** under **AI access**. Access also requires an active plan.
The local client keeps private credentials in `~/.local/share/huefetch/agent-links`. Never share this file.
The service stores a hash of each credential. The browser receives a public reference.
Your AI app receives the palette data and audit results. The page address and content stay outside the library service.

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

Uncheck **Allow usage reports** in the extension settings to stop reporting. Restart the client.
Leave **Country for usage settings** blank to keep anonymous counts off.
Enter US, GB or NL to use that region’s default. New setups in those regions start with anonymous counts on.
Your client keeps this setting locally. HueFetch uses the totals only to improve the tools.

After successful calls, HueFetch sends tool totals and a daily activity category to huefetch.com.
The request includes today’s UTC date. The previous date stays on the device.
HueFetch uses the last report date on your device to identify first use and returns within 30 days.
The service stores daily totals. Anonymous reports exclude IDs, country, files, URLs, prompts, colors and results.
The host can log IP addresses for network operations. HueFetch keeps these logs separate from analytics.
The optional **Send detailed reports instead** setting adds the version and random installation and call codes.
Only this setting links activity across days. It starts off.
HueFetch clears data older than 60 days on the next measured visit, report or refresh.

To block all reports from version 1.2.0 or later, run the following command.

```sh
mkdir -p ~/.local/share/huefetch && touch ~/.local/share/huefetch/usage-off
```

The saved stop overrides extension settings. Only remove `~/.local/share/huefetch/usage-off` to resume your chosen setting.

## Verify the release

Compare the bundle with [SHA256SUMS](https://github.com/True-North-Technology/huefetch/releases/download/v1.3.0/SHA256SUMS).
Run `python3 build.py` with Python 3.12 or newer to rebuild the bundle from the published installer.
The script checks the installer checksum and copies only the listed files into the bundle.
Read [server.json](server.json) for the package URL, transport and SHA-256 digest.
