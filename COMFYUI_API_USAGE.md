# ComfyUI API Usage Guide

## Endpoint
```
https://cardsorting--comfyui-api-web.modal.run
```

## Available Model
- **Model**: Animagine XL v3.1
- **Checkpoint**: `animagineXLV31_v31.safetensors`
- **Type**: SDXL-based anime model
- **Default Resolution**: 1024x1024
- **Default Steps**: 28
- **Default CFG Scale**: 6.0

## Quick Start

### 1. Basic Image Generation

#### JavaScript/Node.js
```javascript
// Simple image generation with Animagine XL v3.1
async function generateImage(prompt) {
  const response = await fetch('https://cardsorting--comfyui-api-web.modal.run/prompt', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      prompt: {
        "1": {
          "inputs": {
            "ckpt_name": "animagineXLV31_v31.safetensors"
          },
          "class_type": "CheckpointLoaderSimple"
        },
        "2": {
          "inputs": {
            "text": `masterpiece, best quality, very aesthetic, absurdres, ${prompt}`,
            "clip": ["1", 1]
          },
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
          "inputs": {
            "text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
            "clip": ["1", 1]
          },
          "class_type": "CLIPTextEncode"
        },
        "5": {
          "inputs": {
            "width": 1024,
            "height": 1024,
            "batch_size": 1
          },
          "class_type": "EmptyLatentImage"
        },
        "6": {
          "inputs": {
            "samples": ["3", 0],
            "vae": ["1", 2]
          },
          "class_type": "VAEDecode"
        },
        "7": {
          "inputs": {
            "filename_prefix": "ComfyUI",
            "images": ["6", 0]
          },
          "class_type": "SaveImage"
        }
      },
      wait_for_completion: true,
      upload_to_b2: true
    })
  });

  const result = await response.json();
  
  // Extract image URLs
  const images = [];
  if (result.execution?.b2_uploads) {
    for (const [nodeId, uploadData] of Object.entries(result.execution.b2_uploads)) {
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
generateImage("1girl, beautiful anime character, detailed face, colorful hair")
  .then(images => console.log('Generated images:', images))
  .catch(error => console.error('Error:', error));
```

#### Python
```python
import requests
import json

def generate_image(prompt):
    """Generate an image using ComfyUI API with Animagine XL v3.1"""
    
    # Complete workflow for Animagine XL v3.1
    workflow = {
        "1": {
            "inputs": {
                "ckpt_name": "animagineXLV31_v31.safetensors"
            },
            "class_type": "CheckpointLoaderSimple"
        },
        "2": {
            "inputs": {
                "text": f"masterpiece, best quality, very aesthetic, absurdres, {prompt}",
                "clip": ["1", 1]
            },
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
            "inputs": {
                "text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
                "clip": ["1", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "5": {
            "inputs": {
                "width": 1024,
                "height": 1024,
                "batch_size": 1
            },
            "class_type": "EmptyLatentImage"
        },
        "6": {
            "inputs": {
                "samples": ["3", 0],
                "vae": ["1", 2]
            },
            "class_type": "VAEDecode"
        },
        "7": {
            "inputs": {
                "filename_prefix": "ComfyUI",
                "images": ["6", 0]
            },
            "class_type": "SaveImage"
        }
    }
    
    # Submit request
    response = requests.post(
        'https://cardsorting--comfyui-api-web.modal.run/prompt',
        json={
            'prompt': workflow,
            'wait_for_completion': True,
            'upload_to_b2': True
        },
        timeout=600
    )
    
    result = response.json()
    
    # Extract image URLs
    images = []
    if 'execution' in result and 'b2_uploads' in result['execution']:
        for node_id, upload_data in result['execution']['b2_uploads'].items():
            if upload_data.get('type') == 'images':
                for image in upload_data.get('uploads', []):
                    images.append(image['url'])
    
    return images

# Usage
images = generate_image("1girl, beautiful anime character, detailed face, colorful hair")
print("Generated images:", images)
```

#### PHP
```php
<?php
function generateImage($prompt) {
    $workflow = [
        "1" => [
            "inputs" => [
                "ckpt_name" => "animagineXLV31_v31.safetensors"
            ],
            "class_type" => "CheckpointLoaderSimple"
        ],
        "2" => [
            "inputs" => [
                "text" => "masterpiece, best quality, very aesthetic, absurdres, " . $prompt,
                "clip" => ["1", 1]
            ],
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
            "inputs" => [
                "text" => "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
                "clip" => ["1", 1]
            ],
            "class_type" => "CLIPTextEncode"
        ],
        "5" => [
            "inputs" => [
                "width" => 1024,
                "height" => 1024,
                "batch_size" => 1
            ],
            "class_type" => "EmptyLatentImage"
        ],
        "6" => [
            "inputs" => [
                "samples" => ["3", 0],
                "vae" => ["1", 2]
            ],
            "class_type" => "VAEDecode"
        ],
        "7" => [
            "inputs" => [
                "filename_prefix" => "ComfyUI",
                "images" => ["6", 0]
            ],
            "class_type" => "SaveImage"
        ]
    ];
    
    $data = [
        'prompt' => $workflow,
        'wait_for_completion' => true,
        'upload_to_b2' => true
    ];
    
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://cardsorting--comfyui-api-web.modal.run/prompt');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 600);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    if ($httpCode !== 200) {
        throw new Exception("HTTP error: $httpCode");
    }
    
    $result = json_decode($response, true);
    
    // Extract image URLs
    $images = [];
    if (isset($result['execution']['b2_uploads'])) {
        foreach ($result['execution']['b2_uploads'] as $nodeId => $uploadData) {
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
echo "Generated images: " . implode(', ', $images) . "\n";
?>
```

### 2. Async Image Generation (Check Status Later)

#### JavaScript/Node.js
```javascript
// Submit job and check status later
async function generateImageAsync(prompt) {
  // Submit job
  const submitResponse = await fetch('https://cardsorting--comfyui-api-web.modal.run/prompt', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      prompt: {
        "3": {
          "inputs": {
            "text": prompt,
            "clip": ["4", 1]
          },
          "class_type": "CLIPTextEncode"
        },
        "4": {
          "inputs": {
            "ckpt_name": "v1-5-pruned-emaonly.ckpt"
          },
          "class_type": "CheckpointLoaderSimple"
        }
      },
      wait_for_completion: false  // Don't wait
    })
  });

  const submitResult = await submitResponse.json();
  const promptId = submitResult.prompt_id;
  
  // Check status periodically
  while (true) {
    const statusResponse = await fetch(`https://cardsorting--comfyui-api-web.modal.run/history/${promptId}`);
    const statusResult = await statusResponse.json();
    
    if (statusResult[promptId]?.status?.completed) {
      // Job completed, get the results
      return statusResult[promptId];
    }
    
    // Wait 5 seconds before checking again
    await new Promise(resolve => setTimeout(resolve, 5000));
  }
}

// Usage
generateImageAsync("a beautiful sunset over mountains")
  .then(result => console.log('Job completed:', result))
  .catch(error => console.error('Error:', error));
```

#### Python
```python
import requests
import time

def generate_image_async(prompt):
    """Generate image asynchronously"""
    
    workflow = {
        "3": {
            "inputs": {
                "text": prompt,
                "clip": ["4", 1]
            },
            "class_type": "CLIPTextEncode"
        },
        "4": {
            "inputs": {
                "ckpt_name": "v1-5-pruned-emaonly.ckpt"
            },
            "class_type": "CheckpointLoaderSimple"
        }
    }
    
    # Submit job
    response = requests.post(
        'https://cardsorting--comfyui-api-web.modal.run/prompt',
        json={
            'prompt': workflow,
            'wait_for_completion': False  # Don't wait
        }
    )
    
    result = response.json()
    prompt_id = result['prompt_id']
    
    # Check status periodically
    while True:
        status_response = requests.get(
            f'https://cardsorting--comfyui-api-web.modal.run/history/{prompt_id}'
        )
        status_result = status_response.json()
        
        if status_result[prompt_id]['status']['completed']:
            return status_result[prompt_id]
        
        time.sleep(5)  # Wait 5 seconds

# Usage
result = generate_image_async("a beautiful sunset over mountains")
print("Job completed:", result)
```

### 3. Download Generated Images

#### JavaScript/Node.js
```javascript
// Download image by filename
async function downloadImage(filename) {
  const response = await fetch(`https://cardsorting--comfyui-api-web.modal.run/outputs/${filename}`);
  return await response.blob();
}

// Usage
const imageBlob = await downloadImage('ComfyUI_00001_.png');
// Save blob to file or display in browser
```

#### Python
```python
import requests

def download_image(filename):
    """Download generated image"""
    response = requests.get(f'https://cardsorting--comfyui-api-web.modal.run/outputs/{filename}')
    return response.content

# Usage
image_data = download_image('ComfyUI_00001_.png')
with open('downloaded_image.png', 'wb') as f:
    f.write(image_data)
```

### 4. Health Check

#### JavaScript/Node.js
```javascript
// Check if ComfyUI is running
async function checkHealth() {
  const response = await fetch('https://cardsorting--comfyui-api-web.modal.run/');
  return await response.json();
}

// Usage
checkHealth()
  .then(status => console.log('ComfyUI status:', status))
  .catch(error => console.error('Health check failed:', error));
```

#### Python
```python
import requests

def check_health():
    """Check ComfyUI health"""
    response = requests.get('https://cardsorting--comfyui-api-web.modal.run/')
    return response.json()

# Usage
status = check_health()
print("ComfyUI status:", status)
```

## Common Workflow Patterns

### Animagine XL v3.1 Complete Workflow
```json
{
  "1": {
    "inputs": {
      "ckpt_name": "animagineXLV31_v31.safetensors"
    },
    "class_type": "CheckpointLoaderSimple"
  },
  "2": {
    "inputs": {
      "text": "masterpiece, best quality, very aesthetic, absurdres, your prompt here",
      "clip": ["1", 1]
    },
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
    "inputs": {
      "text": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
      "clip": ["1", 1]
    },
    "class_type": "CLIPTextEncode"
  },
  "5": {
    "inputs": {
      "width": 1024,
      "height": 1024,
      "batch_size": 1
    },
    "class_type": "EmptyLatentImage"
  },
  "6": {
    "inputs": {
      "samples": ["3", 0],
      "vae": ["1", 2]
    },
    "class_type": "VAEDecode"
  },
  "7": {
    "inputs": {
      "filename_prefix": "ComfyUI",
      "images": ["6", 0]
    },
    "class_type": "SaveImage"
  }
}
```

### Customizable Parameters
- **Steps**: 20-50 (default: 28)
- **CFG Scale**: 4.0-12.0 (default: 6.0)
- **Resolution**: 1024x1024 (recommended), 768x768, 1152x896
- **Sampler**: euler_ancestral (default), euler, ddim, dpmpp_2m
- **Scheduler**: normal (default), karras, exponential, sgm_uniform

## Error Handling

### JavaScript/Node.js
```javascript
async function generateImageWithErrorHandling(prompt) {
  try {
    const response = await fetch('https://cardsorting--comfyui-api-web.modal.run/prompt', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        prompt: workflow,
        wait_for_completion: true,
        upload_to_b2: true
      })
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    
    if (result.execution?.status === 'error') {
      throw new Error(`Generation failed: ${result.execution.error}`);
    }
    
    return result;
  } catch (error) {
    if (error.name === 'TypeError' && error.message.includes('fetch')) {
      throw new Error('Network error: Unable to connect to ComfyUI');
    }
    throw error;
  }
}
```

### Python
```python
import requests

def generate_image_with_error_handling(prompt):
    try:
        response = requests.post(
            'https://cardsorting--comfyui-api-web.modal.run/prompt',
            json={
                'prompt': workflow,
                'wait_for_completion': True,
                'upload_to_b2': True
            },
            timeout=600
        )
        response.raise_for_status()
        
        result = response.json()
        
        if result.get('execution', {}).get('status') == 'error':
            raise Exception(f"Generation failed: {result['execution']['error']}")
        
        return result
        
    except requests.exceptions.ConnectionError:
        raise Exception("Network error: Unable to connect to ComfyUI")
    except requests.exceptions.Timeout:
        raise Exception("Request timed out")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Request failed: {str(e)}")
```

## Environment Variables

```bash
# .env file
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
```

## Notes

- **No authentication required** for ComfyUI endpoint
- **Model**: Animagine XL v3.1 (anime-style SDXL model)
- **Automatic B2 storage** - images are automatically uploaded to cloud storage
- **Timeout**: Use 600 seconds (10 minutes) for image generation
- **Image URLs**: Generated images are returned as direct URLs to cloud storage
- **Workflow**: Complete ComfyUI workflow JSON structure required
- **Quality prompts**: Use "masterpiece, best quality, very aesthetic, absurdres" for best results
- **Resolution**: 1024x1024 recommended for optimal quality
- **Steps**: 28 steps provide good balance of quality and speed
