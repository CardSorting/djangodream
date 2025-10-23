# Simple API Examples

This file contains the most basic, copy-paste ready examples for both APIs.

## ComfyUI API - Simple Examples

### JavaScript - Generate Image
```javascript
// Copy-paste ready example
async function generateImage(prompt) {
  const response = await fetch('https://cardsorting--comfyui-api-web.modal.run/prompt', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      prompt: {
        "1": {
          "inputs": { "ckpt_name": "animagineXLV31_v31.safetensors" },
          "class_type": "CheckpointLoaderSimple"
        },
        "2": {
          "inputs": { "text": `masterpiece, best quality, very aesthetic, absurdres, ${prompt}`, "clip": ["1", 1] },
          "class_type": "CLIPTextEncode"
        },
        "3": {
          "inputs": {
            "seed": 156680208700286,
            "steps": 28,
            "cfg": 6.0,
            "sampler_name": "euler_ancestral",
            "scheduler": "normal",
            "denoise": 1,
            "model": ["1", 0],
            "positive": ["2", 0],
            "negative": ["4", 0],
            "latent_image": ["5", 0]
          },
          "class_type": "KSampler"
        },
        "4": {
          "inputs": { "text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry", "clip": ["1", 1] },
          "class_type": "CLIPTextEncode"
        },
        "5": {
          "inputs": { "width": 1024, "height": 1024, "batch_size": 1 },
          "class_type": "EmptyLatentImage"
        },
        "6": {
          "inputs": { "samples": ["3", 0], "vae": ["1", 2] },
          "class_type": "VAEDecode"
        },
        "7": {
          "inputs": { "filename_prefix": "ComfyUI", "images": ["6", 0] },
          "class_type": "SaveImage"
        }
      },
      wait_for_completion: true,
      upload_to_b2: true
    })
  });
  
  const result = await response.json();
  
  // Get image URLs
  const images = [];
  if (result.execution?.b2_uploads) {
    for (const uploadData of Object.values(result.execution.b2_uploads)) {
      if (uploadData.type === 'images') {
        for (const image of uploadData.uploads) {
          images.push(image.url);
        }
      }
    }
  }
  
  return images;
}

// Usage
generateImage("1girl, beautiful anime character, detailed face, colorful hair").then(images => console.log(images));
```

### Python - Generate Image
```python
import requests

def generate_image(prompt):
    response = requests.post(
        'https://cardsorting--comfyui-api-web.modal.run/prompt',
        json={
    'prompt': {
        "1": {
            "inputs": {"ckpt_name": "animagineXLV31_v31.safetensors"},
            "class_type": "CheckpointLoaderSimple"
        },
        "2": {
            "inputs": {"text": f"masterpiece, best quality, very aesthetic, absurdres, {prompt}", "clip": ["1", 1]},
            "class_type": "CLIPTextEncode"
        },
        "3": {
            "inputs": {
                "seed": 156680208700286,
                "steps": 28,
                "cfg": 6.0,
                "sampler_name": "euler_ancestral",
                "scheduler": "normal",
                "denoise": 1,
                "model": ["1", 0],
                "positive": ["2", 0],
                "negative": ["4", 0],
                "latent_image": ["5", 0]
            },
            "class_type": "KSampler"
        },
        "4": {
            "inputs": {"text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry", "clip": ["1", 1]},
            "class_type": "CLIPTextEncode"
        },
        "5": {
            "inputs": {"width": 1024, "height": 1024, "batch_size": 1},
            "class_type": "EmptyLatentImage"
        },
        "6": {
            "inputs": {"samples": ["3", 0], "vae": ["1", 2]},
            "class_type": "VAEDecode"
        },
        "7": {
            "inputs": {"filename_prefix": "ComfyUI", "images": ["6", 0]},
            "class_type": "SaveImage"
        }
    },
            'wait_for_completion': True,
            'upload_to_b2': True
        }
    )
    
    result = response.json()
    
    # Get image URLs
    images = []
    if 'execution' in result and 'b2_uploads' in result['execution']:
        for upload_data in result['execution']['b2_uploads'].values():
            if upload_data.get('type') == 'images':
                for image in upload_data.get('uploads', []):
                    images.append(image['url'])
    
    return images

# Usage
images = generate_image("1girl, beautiful anime character, detailed face, colorful hair")
print(images)
```

### PHP - Generate Image
```php
<?php
function generateImage($prompt) {
    $data = [
        'prompt' => [
            "1" => [
                "inputs" => ["ckpt_name" => "animagineXLV31_v31.safetensors"],
                "class_type" => "CheckpointLoaderSimple"
            ],
            "2" => [
                "inputs" => ["text" => "masterpiece, best quality, very aesthetic, absurdres, " . $prompt, "clip" => ["1", 1]],
                "class_type" => "CLIPTextEncode"
            ],
            "3" => [
                "inputs" => [
                    "seed" => 156680208700286,
                    "steps" => 28,
                    "cfg" => 6.0,
                    "sampler_name" => "euler_ancestral",
                    "scheduler" => "normal",
                    "denoise" => 1,
                    "model" => ["1", 0],
                    "positive" => ["2", 0],
                    "negative" => ["4", 0],
                    "latent_image" => ["5", 0]
                ],
                "class_type" => "KSampler"
            ],
            "4" => [
                "inputs" => ["text" => "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry", "clip" => ["1", 1]],
                "class_type" => "CLIPTextEncode"
            ],
            "5" => [
                "inputs" => ["width" => 1024, "height" => 1024, "batch_size" => 1],
                "class_type" => "EmptyLatentImage"
            ],
            "6" => [
                "inputs" => ["samples" => ["3", 0], "vae" => ["1", 2]],
                "class_type" => "VAEDecode"
            ],
            "7" => [
                "inputs" => ["filename_prefix" => "ComfyUI", "images" => ["6", 0]],
                "class_type" => "SaveImage"
            ]
        ],
        'wait_for_completion' => true,
        'upload_to_b2' => true
    ];
    
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://cardsorting--comfyui-api-web.modal.run/prompt');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    
    $response = curl_exec($ch);
    curl_close($ch);
    
    $result = json_decode($response, true);
    
    // Get image URLs
    $images = [];
    if (isset($result['execution']['b2_uploads'])) {
        foreach ($result['execution']['b2_uploads'] as $uploadData) {
            if ($uploadData['type'] === 'images') {
                foreach ($uploadData['uploads'] as $image) {
                    $images[] = $image['url'];
                }
            }
        }
    }
    
    return $images;
}

// Usage
$images = generateImage("1girl, beautiful anime character, detailed face, colorful hair");
print_r($images);
?>
```

## RunPod Video API - Simple Examples

### JavaScript - Generate Video
```javascript
// Copy-paste ready example
async function generateVideo(imageBase64, prompt, apiKey) {
  // Submit job
  const response = await fetch('https://api.runpod.ai/v2/4ysn9sekzaod9k/run', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      input: {
        prompt: prompt,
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
  
  const result = await response.json();
  const jobId = result.id;
  
  // Wait for completion
  while (true) {
    const statusResponse = await fetch(`https://api.runpod.ai/v2/4ysn9sekzaod9k/status/${jobId}`, {
      headers: { 'Authorization': `Bearer ${apiKey}` }
    });
    
    const status = await statusResponse.json();
    
    if (status.status === 'COMPLETED') {
      return status.output.video; // Base64 video data
    } else if (status.status === 'FAILED') {
      throw new Error('Video generation failed');
    }
    
    await new Promise(resolve => setTimeout(resolve, 5000)); // Wait 5 seconds
  }
}

// Usage
const imageBase64 = 'data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQ...';
generateVideo(imageBase64, "a beautiful landscape video", "your-api-key")
  .then(videoData => console.log('Video generated!'))
  .catch(error => console.error('Error:', error));
```

### Python - Generate Video
```python
import requests
import base64
import time

def generate_video(image_path, prompt, api_key):
    # Encode image
    with open(image_path, 'rb') as f:
        image_data = base64.b64encode(f.read()).decode('utf-8')
        image_base64 = f"data:image/jpeg;base64,{image_data}"
    
    # Submit job
    response = requests.post(
        'https://api.runpod.ai/v2/4ysn9sekzaod9k/run',
        headers={'Authorization': f'Bearer {api_key}'},
        json={
            'input': {
                'prompt': prompt,
                'image_base64': image_base64,
                'width': 480,
                'height': 832,
                'length': 81,
                'steps': 10,
                'seed': 42,
                'cfg': 2.0,
                'context_overlap': 48
            }
        }
    )
    
    job_id = response.json()['id']
    
    # Wait for completion
    while True:
        status_response = requests.get(
            f'https://api.runpod.ai/v2/4ysn9sekzaod9k/status/{job_id}',
            headers={'Authorization': f'Bearer {api_key}'}
        )
        
        status = status_response.json()
        
        if status['status'] == 'COMPLETED':
            return status['output']['video']  # Base64 video data
        elif status['status'] == 'FAILED':
            raise Exception('Video generation failed')
        
        time.sleep(5)  # Wait 5 seconds

# Usage
video_data = generate_video('input.jpg', 'a beautiful landscape video', 'your-api-key')
print('Video generated!')
```

### PHP - Generate Video
```php
<?php
function generateVideo($imagePath, $prompt, $apiKey) {
    // Encode image
    $imageData = file_get_contents($imagePath);
    $imageBase64 = 'data:image/jpeg;base64,' . base64_encode($imageData);
    
    // Submit job
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://api.runpod.ai/v2/4ysn9sekzaod9k/run');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
        'input' => [
            'prompt' => $prompt,
            'image_base64' => $imageBase64,
            'width' => 480,
            'height' => 832,
            'length' => 81,
            'steps' => 10,
            'seed' => 42,
            'cfg' => 2.0,
            'context_overlap' => 48
        ]
    ]));
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Authorization: Bearer ' . $apiKey,
        'Content-Type: application/json'
    ]);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    
    $response = curl_exec($ch);
    curl_close($ch);
    
    $jobId = json_decode($response, true)['id'];
    
    // Wait for completion
    while (true) {
        $ch = curl_init();
        curl_setopt($ch, CURLOPT_URL, "https://api.runpod.ai/v2/4ysn9sekzaod9k/status/{$jobId}");
        curl_setopt($ch, CURLOPT_HTTPHEADER, ['Authorization: Bearer ' . $apiKey]);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        
        $response = curl_exec($ch);
        curl_close($ch);
        
        $status = json_decode($response, true);
        
        if ($status['status'] === 'COMPLETED') {
            return $status['output']['video'];  // Base64 video data
        } elseif ($status['status'] === 'FAILED') {
            throw new Exception('Video generation failed');
        }
        
        sleep(5);  // Wait 5 seconds
    }
}

// Usage
$videoData = generateVideo('input.jpg', 'a beautiful landscape video', 'your-api-key');
echo "Video generated!\n";
?>
```

## Environment Setup

### .env file
```bash
# ComfyUI (no auth needed)
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run

# RunPod Video (auth required)
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k
```

## Quick Test Commands

### Test ComfyUI
```bash
# JavaScript (Node.js)
node -e "
const fetch = require('node-fetch');
fetch('https://cardsorting--comfyui-api-web.modal.run/')
  .then(r => r.json())
  .then(console.log);
"

# Python
python -c "
import requests
print(requests.get('https://cardsorting--comfyui-api-web.modal.run/').json())
"

# PHP
php -r "
echo json_encode(json_decode(file_get_contents('https://cardsorting--comfyui-api-web.modal.run/')));
"
```

### Test RunPod (requires API key)
```bash
# JavaScript (Node.js)
node -e "
const fetch = require('node-fetch');
fetch('https://api.runpod.ai/v2/4ysn9sekzaod9k/status/test', {
  headers: {'Authorization': 'Bearer YOUR_API_KEY'}
})
.then(r => r.json())
.then(console.log);
"
```

## Notes

- **ComfyUI**: No authentication required, images auto-uploaded to cloud storage
- **RunPod**: Requires API key, videos returned as base64 data
- **Timeouts**: Use 600 seconds for both APIs
- **Error handling**: Add try-catch blocks for production use
- **Rate limits**: Be mindful of API usage limits
