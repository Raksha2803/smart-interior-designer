class DesignService:
    """Service that combines Gemini and Hugging Face for complete design workflows"""
    
    def __init__(self, gemini_handler, sd_handler):
        """
        Initialize with AI handlers
        
        Args:
            gemini_handler: Instance of GeminiHandler
            sd_handler: Instance of HuggingFaceSDHandler
        """
        self.gemini = gemini_handler
        self.sd = sd_handler
    
    def create_complete_design(self, user_input, room_type, style):
        """
        Create a complete design package including mood board and enhanced prompt
        
        Args:
            user_input: User's description of desired design
            room_type: Type of room (living room, bedroom, etc.)
            style: Design style (modern, traditional, etc.)
            
        Returns:
            Dictionary with moodboard, enhanced prompt, and recommendations
        """
        print(f"Creating complete design for {room_type} in {style} style...")
        
        # Step 1: Generate mood board using Gemini
        moodboard_input = f"{user_input}. Room type: {room_type}, Style: {style}"
        moodboard = self.gemini.generate_moodboard(moodboard_input)
        
        # Step 2: Enhance the design prompt
        enhanced_prompt = self.gemini.enhance_design_prompt(
            user_input, 
            style, 
            room_type
        )
        
        # Step 3: Extract recommendations from mood board
        recommendations = {
            "furniture": moodboard.get("furniture_suggestions", []),
            "materials": moodboard.get("materials", []),
            "colors": moodboard.get("color_palette", []),
            "key_elements": moodboard.get("key_elements", [])
        }
        
        return {
            "moodboard": moodboard,
            "enhanced_prompt": enhanced_prompt,
            "recommendations": recommendations,
            "status": "success"
        }
    
    def generate_design_variations(self, base_prompt, num_variations=3):
        """
        Generate multiple design variations from a base prompt
        
        Args:
            base_prompt: Base design description
            num_variations: Number of variations to generate
            
        Returns:
            List of variation prompts
        """
        variations = []
        
        variation_styles = [
            "with warm, cozy atmosphere",
            "with bright, airy feel",
            "with dramatic, bold elements"
        ]
        
        for i, style_modifier in enumerate(variation_styles[:num_variations]):
            variation_prompt = f"{base_prompt}, {style_modifier}"
            variations.append({
                "variation_number": i + 1,
                "prompt": variation_prompt,
                "style_modifier": style_modifier
            })
        
        return variations
    
    def get_design_feedback(self, design_description, user_feedback):
        """
        Get improvement suggestions based on user feedback
        
        Args:
            design_description: Current design description
            user_feedback: User's feedback or concerns
            
        Returns:
            Gemini's suggestions for improvements
        """
        feedback_prompt = f"""
        Current design: {design_description}
        User feedback: {user_feedback}
        
        As an interior designer, provide specific suggestions to address the user's concerns
        and improve the design. Be practical and considerate of budget.
        """
        
        suggestions = self.gemini.chat(feedback_prompt)
        
        return {
            "original_design": design_description,
            "user_feedback": user_feedback,
            "suggestions": suggestions,
            "status": "success"
        }
