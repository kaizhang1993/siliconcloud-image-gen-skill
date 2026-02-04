---
name: siliconcloud-image-gen
description: Generates images using SiliconCloud's Kolors model via their OpenAI-compatible API. Supports various artistic styles (Cyberpunk, Anime, Photorealistic, etc.). Invoke when user wants to create images using the Kolors model or SiliconCloud.
---

# SiliconCloud Image Generator (Kolors)

This skill generates images using the Kolors model hosted on SiliconCloud. It features **Style Presets** to improve generation quality.

## Prerequisites

- **API Key**: You need a SiliconCloud API key. Get it from [https://cloud.siliconflow.cn/account/ak](https://cloud.siliconflow.cn/account/ak).
- **Env Var**: Set `SILICON_FLOW_API_KEY` environment variable, or pass it as an argument.

## Usage

**Trigger**: "Generate an image of [prompt] in [style] style" or "Use Kolors to create a [style] picture of [prompt]"

**Command**:
```bash
python .trae/skills/siliconcloud-image-gen/generate_image.py --prompt "A beautiful landscape" --style "cyberpunk"
```

## Options

- `--prompt`: The text prompt for image generation (Required).
- `--style`: The artistic style to apply. (Optional).
  - **Supported Styles**: `cyberpunk`, `ghibli`, `shinkai`, `anime`, `photorealistic`, `oil_painting`, `watercolor`, `sketch`, `pixel_art`, `3d_render`.
- `--model`: Image model name (Default: `Kwai-Kolors/Kolors`).
- `--size`: Image size (Default: `1024x1024`).
- `--api_key`: API Key (Optional, overrides env var).
- `--output`: Output filename (Default: `output.png`).

## Implementation Details

1. **Style Application**: Appends style-specific keywords and negative prompts to the user's prompt.
2. **Generation**: Sends the final prompt to the image generation API.
