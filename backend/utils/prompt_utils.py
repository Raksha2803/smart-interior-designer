class PromptUtils:
    """Helper functions for prompt engineering and enhancement"""
    
    # Style-specific keywords for better image generation
    STYLE_KEYWORDS = {
        "modern": "clean lines, minimalist, contemporary furniture, neutral colors, open space, sleek design",
        "traditional": "classic furniture, ornate details, warm colors, elegant, timeless, wood accents",
        "industrial": "exposed brick, metal fixtures, raw materials, Edison bulbs, urban, concrete",
        "scandinavian": "light wood, white walls, cozy, hygge, minimal, functional, natural light",
        "bohemian": "eclectic, colorful, plants, textiles, layered, artistic, global influences",
        "minimalist": "simple, uncluttered, monochrome, essential furniture only, zen, spacious",
        "rustic": "natural wood, stone, warm tones, cozy, farmhouse style, textured",
        "mid-century": "retro furniture, organic shapes, bold colors, 1950s-60s inspired, teak wood",
        "coastal": "light and airy, blues and whites, natural textures, beach-inspired, relaxed",
        "art-deco": "geometric patterns, luxurious, bold colors, glamorous, 1920s style, gold accents"
    }
    
    # Room-specific elements to include
    ROOM_SPECIFICS = {
        "living room": "comfortable seating, coffee table, entertainment area, ambient lighting, conversation area",
        "bedroom": "bed as focal point, nightstands, soft lighting, calming atmosphere, personal space",
        "kitchen": "functional layout, appliances, countertops, storage, task lighting, cooking area",
        "bathroom": "fixtures, tiles, mirror, storage, spa-like, water features",
        "dining room": "dining table, chairs, chandelier, sideboard, entertaining space",
        "home office": "desk, ergonomic chair, storage, good lighting, organized, productive",
        "nursery": "crib, changing table, soft colors, safe, playful elements, comfortable chair"
    }
    
    @staticmethod
    def enhance_prompt(base_prompt, style, room_type):
        """
        Enhance a basic prompt with style and room-specific keywords
        
        Args:
            base_prompt: User's basic description
            style: Design style
            room_type: Type of room
            
        Returns:
            Enhanced prompt string
        """
        style_keywords = PromptUtils.STYLE_KEYWORDS.get(style.lower(), "")
        room_keywords = PromptUtils.ROOM_SPECIFICS.get(room_type.lower(), "")
        
        enhanced = f"{base_prompt}, {style_keywords}, {room_keywords}"
        return enhanced
    
    @staticmethod
    def add_quality_tags(prompt):
        """
        Add quality improvement tags to prompt
        
        Args:
            prompt: Base prompt
            
        Returns:
            Prompt with quality tags
        """
        quality_tags = ", professional interior photography, 8k, high resolution, architectural digest, realistic lighting, detailed textures, award winning design"
        return prompt + quality_tags
    
    @staticmethod
    def create_negative_prompt(avoid_elements=None):
        """
        Create negative prompt to avoid unwanted elements
        
        Args:
            avoid_elements: List of elements to avoid (optional)
            
        Returns:
            Negative prompt string
        """
        base_negative = "blurry, low quality, distorted, amateur, bad lighting, cluttered, messy, dark, unrealistic, ugly, deformed"
        
        if avoid_elements:
            base_negative += ", " + ", ".join(avoid_elements)
        
        return base_negative
    
    @staticmethod
    def add_lighting_context(prompt, lighting_type="natural"):
        """
        Add lighting context to prompt
        
        Args:
            prompt: Base prompt
            lighting_type: Type of lighting (natural, warm, cool, dramatic)
            
        Returns:
            Prompt with lighting context
        """
        lighting_descriptions = {
            "natural": "abundant natural light, large windows, bright and airy",
            "warm": "warm ambient lighting, cozy atmosphere, soft glow",
            "cool": "cool white lighting, modern feel, bright illumination",
            "dramatic": "dramatic lighting, shadows and highlights, mood lighting"
        }
        
        lighting_desc = lighting_descriptions.get(lighting_type, "good lighting")
        return f"{prompt}, {lighting_desc}"
    
    @staticmethod
    def add_color_scheme(prompt, color_scheme):
        """
        Add color scheme to prompt
        
        Args:
            prompt: Base prompt
            color_scheme: Description of color scheme
            
        Returns:
            Prompt with color scheme
        """
        return f"{prompt}, color scheme: {color_scheme}"
    
    @staticmethod
    def create_complete_prompt(
        base_description,
        style="modern",
        room_type="living room",
        lighting="natural",
        color_scheme=None,
        add_quality=True
    ):
        """
        Create a complete, well-structured prompt
        
        Args:
            base_description: User's basic description
            style: Design style
            room_type: Room type
            lighting: Lighting type
            color_scheme: Color scheme (optional)
            add_quality: Whether to add quality tags
            
        Returns:
            Complete enhanced prompt
        """
        # Start with base
        prompt = base_description
        
        # Add style and room specifics
        prompt = PromptUtils.enhance_prompt(prompt, style, room_type)
        
        # Add lighting
        prompt = PromptUtils.add_lighting_context(prompt, lighting)
        
        # Add color scheme if provided
        if color_scheme:
            prompt = PromptUtils.add_color_scheme(prompt, color_scheme)
        
        # Add quality tags
        if add_quality:
            prompt = PromptUtils.add_quality_tags(prompt)
        
        return prompt