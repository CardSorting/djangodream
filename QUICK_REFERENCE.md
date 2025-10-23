# API Quick Reference

## 🎨 ComfyUI Image Generation

### Endpoint
```
https://cardsorting--comfyui-api-web.modal.run
```

### Model
- **Animagine XL v3.1** (`animagineXLV31_v31.safetensors`)
- **Type**: SDXL-based anime model
- **Resolution**: 1024x1024 (recommended)

### Quick Example
```javascript
const response = await fetch('https://cardsorting--comfyui-api-web.modal.run/prompt', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    prompt: {
      "1": { "inputs": { "ckpt_name": "animagineXLV31_v31.safetensors" }, "class_type": "CheckpointLoaderSimple" },
      "2": { "inputs": { "text": `masterpiece, best quality, very aesthetic, absurdres, ${prompt}`, "clip": ["1", 1] }, "class_type": "CLIPTextEncode" },
      "3": { "inputs": { "seed": 156680208700286, "steps": 28, "cfg": 6.0, "sampler_name": "euler_ancestral", "scheduler": "normal", "denoise": 1, "model": ["1", 0], "positive": ["2", 0], "negative": ["4", 0], "latent_image": ["5", 0] }, "class_type": "KSampler" },
      "4": { "inputs": { "text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry", "clip": ["1", 1] }, "class_type": "CLIPTextEncode" },
      "5": { "inputs": { "width": 1024, "height": 1024, "batch_size": 1 }, "class_type": "EmptyLatentImage" },
      "6": { "inputs": { "samples": ["3", 0], "vae": ["1", 2] }, "class_type": "VAEDecode" },
      "7": { "inputs": { "filename_prefix": "ComfyUI", "images": ["6", 0] }, "class_type": "SaveImage" }
    },
    wait_for_completion: true,
    upload_to_b2: true
  })
});
```

### Key Features
- ✅ No authentication required
- ✅ Automatic cloud storage
- ✅ Returns image URLs
- ✅ 600s timeout

---

## 🎬 RunPod Video Generation

### Endpoint
```
https://api.runpod.ai/v2/4ysn9sekzaod9k/run
```

### Model
- **Wan2.2** (image-to-video model)
- **Input**: Image + text prompt
- **Output**: Base64 video data

### Quick Example
```javascript
const response = await fetch('https://api.runpod.ai/v2/4ysn9sekzaod9k/run', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${apiKey}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    input: {
      prompt: "a beautiful landscape video",
      image_base64: imageBase64,
      width: 480,
      height: 832,
      length: 81,
      steps: 10,
      seed: 42,
      cfg: 2.0,
      context_overlap: 48
    }
  })
});
```

### Key Features
- 🔑 Requires API key
- 📹 Returns base64 video data
- ⏱️ 600s timeout
- 💰 Pay-per-use

---

## 🔧 Environment Variables

```bash
# ComfyUI
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run

# RunPod Video
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k
```

## 📊 Status Codes

### ComfyUI
- `200` - Success
- `400` - Bad request
- `500` - Server error

### RunPod
- `200` - Success
- `401` - Invalid API key
- `429` - Rate limit exceeded
- `500` - Server error

## 🎯 Best Practices

1. **Always use timeouts** (600s for generation)
2. **Implement retry logic** for transient failures
3. **Handle errors gracefully** with proper logging
4. **Cache results** when possible
5. **Monitor usage** and costs

## 🚀 Quick Test Commands

### Test ComfyUI
```bash
curl https://cardsorting--comfyui-api-web.modal.run/
```

### Test RunPod (requires API key)
```bash
curl -H "Authorization: Bearer YOUR_API_KEY" \
     https://api.runpod.ai/v2/4ysn9sekzaod9k/status/test
```

---

**📚 For detailed examples, see the full documentation files in this folder.**
