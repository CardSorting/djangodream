# RunPod Video API Usage Guide

## Endpoint
```
https://api.runpod.ai/v2/4ysn9sekzaod9k/run
```

## Authentication
Requires RunPod API key:
```
Authorization: Bearer YOUR_RUNPOD_API_KEY
```

## Quick Start

### 1. Basic Video Generation from Image

#### JavaScript/Node.js
```javascript
// Simple video generation from image
async function generateVideo(imageBase64, prompt, apiKey) {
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
  return result.id; // Job ID
}

// Usage
const imageBase64 = 'data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQ...';
const jobId = await generateVideo(imageBase64, "a beautiful landscape video", "your-api-key");
console.log('Job ID:', jobId);
```

#### Python
```python
import requests
import base64

def generate_video(image_path, prompt, api_key):
    """Generate video from image using RunPod API"""
    
    # Encode image to base64
    with open(image_path, 'rb') as image_file:
        image_data = base64.b64encode(image_file.read()).decode('utf-8')
        image_base64 = f"data:image/jpeg;base64,{image_data}"
    
    # Submit job
    response = requests.post(
        'https://api.runpod.ai/v2/4ysn9sekzaod9k/run',
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        },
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
    
    result = response.json()
    return result['id']  # Job ID

# Usage
job_id = generate_video('input.jpg', 'a beautiful landscape video', 'your-api-key')
print('Job ID:', job_id)
```

#### PHP
```php
<?php
function generateVideo($imagePath, $prompt, $apiKey) {
    // Encode image to base64
    $imageData = file_get_contents($imagePath);
    $imageBase64 = 'data:image/jpeg;base64,' . base64_encode($imageData);
    
    $data = [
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
    ];
    
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://api.runpod.ai/v2/4ysn9sekzaod9k/run');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Authorization: Bearer ' . $apiKey,
        'Content-Type: application/json'
    ]);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    if ($httpCode !== 200) {
        throw new Exception("HTTP error: $httpCode");
    }
    
    $result = json_decode($response, true);
    return $result['id']; // Job ID
}

// Usage
$jobId = generateVideo('input.jpg', 'a beautiful landscape video', 'your-api-key');
echo "Job ID: $jobId\n";
?>
```

### 2. Check Job Status

#### JavaScript/Node.js
```javascript
// Check job status
async function checkJobStatus(jobId, apiKey) {
  const response = await fetch(`https://api.runpod.ai/v2/4ysn9sekzaod9k/status/${jobId}`, {
    headers: {
      'Authorization': `Bearer ${apiKey}`,
    }
  });

  const result = await response.json();
  return result;
}

// Usage
const status = await checkJobStatus(jobId, apiKey);
console.log('Job status:', status.status);
console.log('Job result:', status.output);
```

#### Python
```python
import requests

def check_job_status(job_id, api_key):
    """Check RunPod job status"""
    response = requests.get(
        f'https://api.runpod.ai/v2/4ysn9sekzaod9k/status/{job_id}',
        headers={
            'Authorization': f'Bearer {api_key}'
        }
    )
    
    result = response.json()
    return result

# Usage
status = check_job_status(job_id, api_key)
print('Job status:', status['status'])
print('Job result:', status.get('output'))
```

#### PHP
```php
<?php
function checkJobStatus($jobId, $apiKey) {
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, "https://api.runpod.ai/v2/4ysn9sekzaod9k/status/{$jobId}");
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Authorization: Bearer ' . $apiKey
    ]);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    
    if ($httpCode !== 200) {
        throw new Exception("HTTP error: $httpCode");
    }
    
    return json_decode($response, true);
}

// Usage
$status = checkJobStatus($jobId, $apiKey);
echo "Job status: " . $status['status'] . "\n";
echo "Job result: " . json_encode($status['output']) . "\n";
?>
```

### 3. Wait for Completion

#### JavaScript/Node.js
```javascript
// Wait for job completion
async function waitForCompletion(jobId, apiKey, timeout = 600) {
  const startTime = Date.now();
  
  while (true) {
    const elapsed = Date.now() - startTime;
    
    if (elapsed > timeout * 1000) {
      throw new Error(`Video generation timed out after ${timeout} seconds`);
    }
    
    const status = await checkJobStatus(jobId, apiKey);
    
    if (status.status === 'COMPLETED') {
      return status;
    } else if (status.status === 'FAILED') {
      throw new Error(`Video generation failed: ${status.error || 'Unknown error'}`);
    } else if (['IN_QUEUE', 'IN_PROGRESS'].includes(status.status)) {
      console.log(`Status: ${status.status}, waiting...`);
      await new Promise(resolve => setTimeout(resolve, 5000)); // Wait 5 seconds
    } else {
      console.log(`Unexpected status: ${status.status}`);
      await new Promise(resolve => setTimeout(resolve, 5000));
    }
  }
}

// Usage
try {
  const result = await waitForCompletion(jobId, apiKey);
  console.log('Video generation completed!');
  console.log('Video data:', result.output.video);
} catch (error) {
  console.error('Error:', error.message);
}
```

#### Python
```python
import time

def wait_for_completion(job_id, api_key, timeout=600):
    """Wait for job completion"""
    start_time = time.time()
    
    while True:
        elapsed = time.time() - start_time
        
        if elapsed > timeout:
            raise TimeoutError(f"Video generation timed out after {timeout} seconds")
        
        status = check_job_status(job_id, api_key)
        
        if status['status'] == 'COMPLETED':
            return status
        elif status['status'] == 'FAILED':
            error_msg = status.get('error', 'Unknown error')
            raise RuntimeError(f"Video generation failed: {error_msg}")
        elif status['status'] in ['IN_QUEUE', 'IN_PROGRESS']:
            print(f"Status: {status['status']}, waiting...")
            time.sleep(5)  # Wait 5 seconds
        else:
            print(f"Unexpected status: {status['status']}")
            time.sleep(5)

# Usage
try:
    result = wait_for_completion(job_id, api_key)
    print('Video generation completed!')
    print('Video data available:', 'video' in result.get('output', {}))
except Exception as e:
    print('Error:', str(e))
```

### 4. Save Video Result

#### JavaScript/Node.js
```javascript
// Save video from result
function saveVideo(result, outputPath) {
  if (result.status !== 'COMPLETED') {
    throw new Error(`Cannot save video: job status is ${result.status}`);
  }
  
  const videoBase64 = result.output?.video;
  if (!videoBase64) {
    throw new Error('No video data found in result');
  }
  
  // Remove data URI prefix if present
  const base64Data = videoBase64.includes(',') 
    ? videoBase64.split(',')[1] 
    : videoBase64;
  
  const videoBuffer = Buffer.from(base64Data, 'base64');
  
  require('fs').writeFileSync(outputPath, videoBuffer);
  return true;
}

// Usage
try {
  const result = await waitForCompletion(jobId, apiKey);
  saveVideo(result, './output.mp4');
  console.log('Video saved to output.mp4');
} catch (error) {
  console.error('Error saving video:', error.message);
}
```

#### Python
```python
import base64
import os

def save_video(result, output_path):
    """Save video from result"""
    if result['status'] != 'COMPLETED':
        raise ValueError(f"Cannot save video: job status is {result['status']}")
    
    output_data = result.get('output', {})
    video_base64 = output_data.get('video')
    
    if not video_base64:
        raise ValueError("No video data found in result")
    
    # Remove data URI prefix if present
    if video_base64.startswith('data:'):
        video_base64 = video_base64.split(',', 1)[1]
    
    # Decode and save
    video_data = base64.b64decode(video_base64)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'wb') as f:
        f.write(video_data)
    
    return True

# Usage
try:
    result = wait_for_completion(job_id, api_key)
    save_video(result, './output.mp4')
    print('Video saved to output.mp4')
except Exception as e:
    print('Error saving video:', str(e))
```

#### PHP
```php
<?php
function saveVideo($result, $outputPath) {
    if ($result['status'] !== 'COMPLETED') {
        throw new Exception("Cannot save video: job status is {$result['status']}");
    }
    
    $videoBase64 = $result['output']['video'] ?? null;
    if (!$videoBase64) {
        throw new Exception("No video data found in result");
    }
    
    // Remove data URI prefix if present
    if (strpos($videoBase64, ',') !== false) {
        $videoBase64 = explode(',', $videoBase64, 2)[1];
    }
    
    $videoData = base64_decode($videoBase64);
    
    $dir = dirname($outputPath);
    if (!is_dir($dir)) {
        mkdir($dir, 0755, true);
    }
    
    file_put_contents($outputPath, $videoData);
    return true;
}

// Usage
try {
    $result = waitForCompletion($jobId, $apiKey);
    saveVideo($result, './output.mp4');
    echo "Video saved to output.mp4\n";
} catch (Exception $e) {
    echo "Error saving video: " . $e->getMessage() . "\n";
}
?>
```

### 5. Complete Example - Generate and Save Video

#### JavaScript/Node.js
```javascript
// Complete example: generate video from image URL
async function generateVideoFromUrl(imageUrl, prompt, apiKey) {
  try {
    // Download and encode image
    const imageResponse = await fetch(imageUrl);
    const imageArrayBuffer = await imageResponse.arrayBuffer();
    const imageBase64 = Buffer.from(imageArrayBuffer).toString('base64');
    const contentType = imageResponse.headers.get('content-type') || 'image/jpeg';
    const imageDataUri = `data:${contentType};base64,${imageBase64}`;
    
    // Submit job
    const jobId = await generateVideo(imageDataUri, prompt, apiKey);
    console.log('Job submitted:', jobId);
    
    // Wait for completion
    const result = await waitForCompletion(jobId, apiKey);
    console.log('Job completed!');
    
    // Save video
    saveVideo(result, './generated_video.mp4');
    console.log('Video saved successfully!');
    
    return result;
  } catch (error) {
    console.error('Error:', error.message);
    throw error;
  }
}

// Usage
generateVideoFromUrl(
  'https://example.com/image.jpg',
  'a beautiful landscape video with flowing water',
  'your-api-key'
);
```

#### Python
```python
import requests
import base64
import time

def generate_video_from_url(image_url, prompt, api_key):
    """Complete example: generate video from image URL"""
    try:
        # Download and encode image
        image_response = requests.get(image_url)
        image_response.raise_for_status()
        
        image_base64 = base64.b64encode(image_response.content).decode('utf-8')
        content_type = image_response.headers.get('content-type', 'image/jpeg')
        image_data_uri = f"data:{content_type};base64,{image_base64}"
        
        # Submit job
        job_id = generate_video_from_base64(image_data_uri, prompt, api_key)
        print(f'Job submitted: {job_id}')
        
        # Wait for completion
        result = wait_for_completion(job_id, api_key)
        print('Job completed!')
        
        # Save video
        save_video(result, './generated_video.mp4')
        print('Video saved successfully!')
        
        return result
    except Exception as e:
        print(f'Error: {str(e)}')
        raise

def generate_video_from_base64(image_base64, prompt, api_key):
    """Generate video from base64 image data"""
    response = requests.post(
        'https://api.runpod.ai/v2/4ysn9sekzaod9k/run',
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        },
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
    
    result = response.json()
    return result['id']

# Usage
generate_video_from_url(
    'https://example.com/image.jpg',
    'a beautiful landscape video with flowing water',
    'your-api-key'
)
```

## Job Status Values

- `IN_QUEUE`: Job is waiting to be processed
- `IN_PROGRESS`: Job is currently being processed  
- `COMPLETED`: Job completed successfully
- `FAILED`: Job failed with an error

## Error Handling

### JavaScript/Node.js
```javascript
async function generateVideoWithErrorHandling(imageBase64, prompt, apiKey) {
  try {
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

    if (!response.ok) {
      if (response.status === 401) {
        throw new Error('Invalid API key');
      } else if (response.status === 429) {
        throw new Error('Rate limit exceeded');
      } else {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
    }

    const result = await response.json();
    
    if (!result.id) {
      throw new Error('No job ID returned from RunPod');
    }
    
    return result.id;
  } catch (error) {
    if (error.name === 'TypeError' && error.message.includes('fetch')) {
      throw new Error('Network error: Unable to connect to RunPod');
    }
    throw error;
  }
}
```

### Python
```python
import requests

def generate_video_with_error_handling(image_base64, prompt, api_key):
    try:
        response = requests.post(
            'https://api.runpod.ai/v2/4ysn9sekzaod9k/run',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            },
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
        
        if response.status_code == 401:
            raise Exception('Invalid API key')
        elif response.status_code == 429:
            raise Exception('Rate limit exceeded')
        
        response.raise_for_status()
        
        result = response.json()
        
        if 'id' not in result:
            raise Exception('No job ID returned from RunPod')
        
        return result['id']
        
    except requests.exceptions.ConnectionError:
        raise Exception('Network error: Unable to connect to RunPod')
    except requests.exceptions.Timeout:
        raise Exception('Request timed out')
    except requests.exceptions.RequestException as e:
        raise Exception(f'Request failed: {str(e)}')
```

## Environment Variables

```bash
# .env file
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k
```

## Notes

- **Authentication required**: You need a valid RunPod API key
- **Image format**: Images should be in JPEG, PNG, or other common formats
- **Video output**: Videos are returned as base64-encoded MP4 files
- **Timeout**: Use 600 seconds (10 minutes) for video generation
- **Polling**: Check status every 5 seconds for best performance
- **File size**: Generated videos are typically 5-50MB depending on length and quality
