import os
import sys
import json
import argparse
import requests
import time

# --- Style Definitions ---
STYLES = {
    "cyberpunk": {
        "suffix": "cyberpunk style, neon lights, high tech, futuristic city, rain-slicked streets, vibrant colors, highly detailed, 8k resolution, ray tracing, cinematic lighting, volumetric fog",
        "negative": "low quality, blurry, dull, natural, vintage, rustic, simple"
    },
    "ghibli": {
        "suffix": "studio ghibli style, hayao miyazaki style, anime, cel shaded, hand drawn, vibrant colors, lush greenery, fluffy clouds, soft lighting, whimsical, detailed background, masterpiece, best quality",
        "negative": "photorealistic, 3d, ugly, deformed, low quality, grainy, noise, grayscale, harsh lines"
    },
    "shinkai": {
        "suffix": "makoto shinkai style, anime, kimi no na wa style, hyper-realistic sky, lens flare, sparkling water, emotional, high contrast, vivid colors, detailed clouds, cinematic composition, 8k",
        "negative": "low resolution, blurry, dull colors, flat, simple background, ugly face"
    },
    "anime": { # General Anime fallback
        "suffix": "anime style, high quality, detailed, vibrant, cel shaded, beautiful composition, masterpiece",
        "negative": "photorealistic, 3d, ugly, deformed, low quality, sketch"
    },
    "photorealistic": {
        "suffix": "photorealistic, 8k, raw photo, dslr, ultra detailed, film grain, cinematic lighting, sharp focus, depth of field, f/1.8, bokeh",
        "negative": "cartoon, anime, painting, drawing, illustration, low quality, blur, over-saturated"
    },
    "oil_painting": {
        "suffix": "oil painting style, textured brushstrokes, impasto, classical art, masterpiece, vincent van gogh style, rich colors, canvas texture",
        "negative": "photorealistic, digital art, smooth, flat, low quality, vector"
    },
    "watercolor": {
        "suffix": "watercolor painting, soft edges, artistic, wet on wet, pastel colors, dreamy, detailed, paper texture, ink lines",
        "negative": "photorealistic, harsh lines, strong contrast, neon, digital art"
    },
    "sketch": {
        "suffix": "pencil sketch, graphite, charcoal, rough lines, artistic, monochrome, detailed shading, cross-hatching",
        "negative": "color, photorealistic, 3d, smooth, digital painting"
    },
    "pixel_art": {
        "suffix": "pixel art, 16-bit, retro game style, dithering, limited palette, sharp edges, sprite",
        "negative": "blur, anti-aliasing, vector, high resolution, photorealistic, 3d"
    },
    "3d_render": {
        "suffix": "3d render, unreal engine 5, octane render, cgi, ray tracing, global illumination, high poly, detailed textures, ambient occlusion",
        "negative": "2d, flat, sketch, painting, low poly, anime"
    }
}

def generate_image(prompt, style=None, model="Kwai-Kolors/Kolors", size="1024x1024", api_key=None, output_file="output.png"):
    api_key = api_key or os.environ.get("SILICON_FLOW_API_KEY")
    
    if not api_key:
        print("Error: SILICON_FLOW_API_KEY not found. Please set the environment variable or pass --api_key.")
        return

    # 1. Style Application
    final_prompt = prompt
    negative_prompt = "nsfw, lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry" # Base negative
    
    if style and style.lower() in STYLES:
        style_config = STYLES[style.lower()]
        # Append style suffix
        final_prompt = f"{prompt}, {style_config['suffix']}"
        # Append style-specific negative prompt
        if "negative" in style_config:
            negative_prompt += f", {style_config['negative']}"
        print(f"Applied Style: {style}")
    elif style:
        print(f"Warning: Style '{style}' not found. Available: {', '.join(STYLES.keys())}")

    # 2. Image Generation
    url = "https://api.siliconflow.cn/v1/images/generations"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": model,
        "prompt": final_prompt,
        "size": size,
        "n": 1
    }
    
    print(f"Sending request to {url}...")
    print(f"Final Prompt: {final_prompt}")
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        
        if response.status_code != 200:
            print(f"Error: API request failed with status code {response.status_code}")
            print(response.text)
            return

        data = response.json()
        
        if "data" not in data or not data["data"]:
            print("Error: No image data received.")
            print(json.dumps(data, indent=2))
            return
            
        image_url = data["data"][0]["url"]
        print(f"Image generated successfully: {image_url}")
        
        # Download image
        print(f"Downloading to {output_file}...")
        img_response = requests.get(image_url)
        if img_response.status_code == 200:
            with open(output_file, "wb") as f:
                f.write(img_response.content)
            print(f"Done! Image saved to {output_file}")
        else:
            print(f"Error downloading image: {img_response.status_code}")
            
    except Exception as e:
        print(f"Exception occurred: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate images using SiliconCloud Kolors model")
    parser.add_argument("--prompt", required=True, help="Text prompt for image generation")
    parser.add_argument("--style", help=f"Artistic style. Choices: {', '.join(STYLES.keys())}")
    parser.add_argument("--model", default="Kwai-Kolors/Kolors", help="Image Model ID")
    parser.add_argument("--size", default="1024x1024", help="Image size")
    parser.add_argument("--api_key", help="SiliconCloud API Key")
    parser.add_argument("--output", default="output.png", help="Output filename")
    
    args = parser.parse_args()
    
    generate_image(
        prompt=args.prompt,
        style=args.style,
        model=args.model,
        size=args.size,
        api_key=args.api_key,
        output_file=args.output
    )
