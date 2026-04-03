import google.generativeai as genai
from PIL import Image
import json

class GeminiHandler:
    def __init__(self, api_key):
        
        genai.configure(api_key=api_key)
        self.text_model = genai.GenerativeModel("gemini-2.5-flash")
        self.vision_model = genai.GenerativeModel("gemini-2.5-flash")

        
    def chat(self, message, conversation_history=None):
        """Handle conversational queries about interior design"""
        system_prompt = """You are an expert interior designer assistant. 
        Help users with interior design questions, provide creative suggestions, 
        and guide them through the design process. Be friendly, creative, and practical."""
        
        full_prompt = f"{system_prompt}\n\nUser: {message}\n\nAssistant:"
        
        response = self.text_model.generate_content(full_prompt)
        return response.text
    
    def enhance_design_prompt(self, user_prompt, style, room_type):
        """Enhance user's design description for better image generation"""
        enhancement_prompt = f"""As an interior design expert, enhance this design description for AI image generation.
        
User's description: {user_prompt}
Room type: {room_type}
Style: {style}

Create a detailed, vivid prompt for image generation that includes:
- Specific design elements
- Color schemes
- Lighting details
- Materials and textures
- Furniture arrangement
- Atmosphere and mood

Return ONLY the enhanced prompt, no explanations. Make it detailed but concise (under 100 words)."""

        response = self.text_model.generate_content(enhancement_prompt)
        enhanced = response.text.strip()
        
        # Add quality modifiers for better results
        quality_tags = ", professional interior photography, high detail, realistic lighting, 8k"
        return enhanced + quality_tags
    
    def analyze_room_image(self, image_path):
        """Analyze an uploaded room image"""
        image = Image.open(image_path)
        
        analysis_prompt = """Analyze this interior space in detail. Describe:
1. Room type and approximate size
2. Current design style
3. Color scheme
4. Furniture and layout
5. Lighting
6. Strengths and areas for improvement

Be specific and detailed."""

        response = self.vision_model.generate_content([analysis_prompt, image])
        return response.text
    
    def create_redesign_prompt(self, analysis, target_style, user_preferences=""):
        """Create a redesign prompt based on room analysis"""
        redesign_prompt = f"""Based on this room analysis:
{analysis}

Create a detailed prompt to redesign this space in {target_style} style.
User preferences: {user_preferences if user_preferences else "None specified"}

Keep the room layout and structure but transform the style, colors, and furnishings.
Return ONLY the redesign prompt, no explanations. Make it vivid and detailed."""

        response = self.text_model.generate_content(redesign_prompt)
        enhanced = response.text.strip()
        
        quality_tags = ", professional interior photography, high detail, realistic"
        return enhanced + quality_tags
    
    def generate_moodboard(self, user_preferences):
        """Generate mood board suggestions with color palettes"""
        moodboard_prompt = f"""Create a detailed interior design mood board based on:
{user_preferences}

Provide in JSON format:
{{
    "style": "style name",
    "description": "brief description",
    "color_palette": [
        {{"name": "color name", "hex": "#hexcode", "usage": "where to use"}},
        ...5 colors total
    ],
    "materials": ["material1", "material2", "material3"],
    "key_elements": ["element1", "element2", "element3"],
    "furniture_suggestions": ["item1", "item2", "item3"],
    "decorative_accents": ["accent1", "accent2", "accent3"]
}}

Return ONLY valid JSON, no markdown or explanations."""

        response = self.text_model.generate_content(moodboard_prompt)
        
        try:
            text = response.text.strip()
            
            # FIX 1: Correctly remove markdown code blocks (e.g., ```json...```)
            if text.startswith("```"):
                parts = text.split("```")
                if len(parts) >= 2:
                    # Take the content between the first two "```"
                    text = parts[1].strip() 
            
            # Remove 'json' label if present
            if text.lower().startswith("json"):
                text = text[4:].strip()
            
            moodboard_data = json.loads(text)
            return moodboard_data
        
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return {
                "style": "Modern",
                "description": response.text,
                "color_palette": [],
                "materials": [],
                "key_elements": [],
                "furniture_suggestions": [],
                "decorative_accents": []
            }
    
    def suggest_furniture_arrangement(self, room_type, dimensions, style):
        """Suggest furniture arrangement"""
        arrangement_prompt = f"""As an interior design expert, suggest furniture arrangement for:

Room Type: {room_type}
Dimensions: {dimensions}
Style: {style}

Provide detailed suggestions including:
1. Focal point and room flow

2. Specific furniture pieces with approximate dimensions
3. Placement recommendations
4. Traffic flow considerations
5. Lighting placement
6. Decor suggestions

Be specific and practical."""

        response = self.text_model.generate_content(arrangement_prompt)
        return response.text