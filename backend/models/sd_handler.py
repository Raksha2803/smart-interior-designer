import requests
import time
import os
import json

class HuggingFaceSDHandler:
    """Stable Diffusion using Hugging Face Inference API"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        # The URL for the default text-to-image model
        self.api_url = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
        self.headers = {"Authorization": f"Bearer {api_key}"}
        print("✅ Hugging Face handler initialized ")
    
    def text_to_image(
        self, 
        prompt, 
        output_path,
        negative_prompt="blurry, bad quality, distorted, ugly",
        width=768,
        height=768,
        num_inference_steps=50,
        guidance_scale=7.5,
        seed=None,
        **kwargs
    ):
        """Generate image from text prompt """
        
        print(f"🎨 Generating image: {prompt[:60]}...")
        
        payload = {
            "inputs": prompt,
             "parameters": {
                 "width": width,
                 "height": height,
                 "num_inference_steps": num_inference_steps,
                 "guidance_scale": guidance_scale,
                 "negative_prompt": negative_prompt # Added negative prompt for T2I
        }
        }
        
        if seed is not None:
            payload.setdefault("parameters", {})["seed"] = seed
        
        # Make request
        response = requests.post(
            self.api_url, 
            headers=self.headers, 
            json=payload,
            timeout=120
        )
        
        # Handle model loading (first time may take longer)
        if response.status_code == 503:
            print("⏳ Model is loading... waiting 20 seconds...")
            time.sleep(20)
            response = requests.post(
                self.api_url, 
                headers=self.headers, 
                json=payload,
                timeout=120
            )
        
        if response.status_code == 200:
            # Save image
            with open(output_path, 'wb') as f:
                f.write(response.content)
            print(f"✅ Image saved: {output_path}")
            return output_path
        else:
            error_msg = f"Error {response.status_code}: {response.text}"
            print(f"❌ {error_msg}")
            raise Exception(error_msg)
    
    def image_to_image(
        self,
        input_image_path,
        prompt,
        output_path,
        negative_prompt="blurry, bad quality",
        strength=0.75,
        num_inference_steps=50,
        guidance_scale=7.5,
        seed=None,
        **kwargs
    ):
        """Transform existing image based on prompt """
        
        print(f"🔄 Transforming image: {prompt[:60]}...")
        
        # --- FIX APPLIED HERE ---
        # Changed the model name from 'timbrooks/instruct-pix2pix' to the newer, 
        # more reliable official Hugging Face image-to-image model for better stability
        # api_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2-1"
        # Since we're  a newer standard model endpoint, let's use the correct task format.
        # However, for the Instruct-pix2pix task you had, let's revert to the model 
        # that definitely supports the instruct format for room redesigns.
        # The 'timbrooks/inusingstruct-pix2pix' URL in the router should work, 
        # but let's try the *non-router* endpoint for maximum compatibility.
        # This is the standard Inference API URL for the instruct-pix2pix model.
        api_url = "https://api-inference.huggingface.co/models/black-forest-labs/FLUX.2-dev"

        
        # Read image
        with open(input_image_path, 'rb') as f:
            image_bytes = f.read()
        
        # Step 1: Define the full text payload (prompt + parameters)
        payload_json = {
            # Instruct-pix2pix uses the prompt as the instruction
            "inputs": prompt, 
            "image": image_bytes,
            "parameters": {
                # Note: instruct-pix2pix model parameter names might differ slightly from SDXL.
                # 'image_guidance_scale' is correct for this model.
                "strength": strength,
                "guidance_scale": guidance_scale,
                "num_inference_steps": num_inference_steps,
                "negative_prompt": negative_prompt,
            }
        }

        # Combine the binary file and the JSON payload into the 'files' dictionary.
        files = {
            'image': ('input_image.jpg', image_bytes, 'image/jpeg'),
            'data': (None, json.dumps(payload_json), 'application/json')
        }
        
        # Execute the request (note: we only pass 'files', not a separate 'data' or 'json' parameter)
        response = requests.post(
            api_url, # Ensure we use the locally defined api_url here
            headers=self.headers,
            files=files, 
            timeout=120
        )
        
        # Handle model loading (503 retry logic)
        if response.status_code == 503:
            print("⏳ Model loading... waiting 20 seconds...")
            time.sleep(20)
            
            # Retry request with the same files payload
            response = requests.post(
                api_url, # And here!
                headers=self.headers,
                files=files, 
                timeout=120
            )
            
        if response.status_code == 200 and response.headers.get("content-type", "").startswith("image"):
            with open(output_path, 'wb') as f:
                f.write(response.content)
            print(f"✅ Image saved: {output_path}")
            return output_path
        else:
            # Added more descriptive error handling
            error_detail = response.text
            try:
                error_detail = response.json().get('error', response.text)
            except json.JSONDecodeError:
                pass # Use the raw text if JSON decoding fails
                
            error_msg = f"Unexpected response (Status {response.status_code}): {error_detail}"
            print(f"❌ {error_msg}")
            raise Exception(error_msg)
        
    def generate_variations(
        self,
        prompt,
        output_dir,
        num_variations=4,
        **kwargs
    ):
        """Generate multiple variations"""
        os.makedirs(output_dir, exist_ok=True)
        output_paths = []
        
        for i in range(num_variations):
            output_path = os.path.join(output_dir, f"variation_{i+1}.png")
            seed = (kwargs.get('seed', 0) + i) if 'seed' in kwargs else None
            
            try:
                self.text_to_image(
                    prompt=prompt,
                    output_path=output_path,
                    seed=seed,
                    **{k: v for k, v in kwargs.items() if k != 'seed'}
                )
                output_paths.append(output_path)
            except Exception as e:
                print(f"⚠️ Variation {i+1} failed: {e}")
        
        return output_paths