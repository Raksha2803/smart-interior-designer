from colorthief import ColorThief
import colorsys

class ColorService:
    """Service for extracting and analyzing colors from images"""
    
    def rgb_to_hex(self, rgb):
        """Convert RGB tuple to hex color code"""
        return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])
    
    def get_color_name(self, rgb):
        """Get approximate color name from RGB values"""
        r, g, b = rgb
        
        # Simple color naming logic
        if max(r, g, b) < 50:
            return "Black"
        elif min(r, g, b) > 200:
            return "White"
        elif r > g and r > b:
            if r > 200:
                return "Red" if g < 100 else "Orange"
            else:
                return "Maroon" if g < 100 else "Brown"
        elif g > r and g > b:
            if g > 200:
                return "Lime" if b < 100 else "Cyan"
            else:
                return "Green" if b < 100 else "Teal"
        elif b > r and b > g:
            if b > 200:
                return "Blue" if r < 100 else "Purple"
            else:
                return "Navy" if r < 100 else "Indigo"
        else:
            if r > 180 and g > 180 and b > 180:
                return "Light Gray"
            elif r > 100 and g > 100 and b > 100:
                return "Gray"
            else:
                return "Dark Gray"
    
    def extract_palette(self, image_path, num_colors=5):
        """
        Extract color palette from an image
        
        Args:
            image_path: Path to the image file
            num_colors: Number of colors to extract (default 5)
            
        Returns:
            Dictionary with dominant color and palette
        """
        try:
            # Create ColorThief object
            color_thief = ColorThief(image_path)
            
            # Get the dominant color
            dominant_color = color_thief.get_color(quality=1)
            
            # Get a color palette
            palette = color_thief.get_palette(color_count=num_colors, quality=1)
            
            # Build color list with names and hex codes
            colors = []
            for rgb in palette:
                colors.append({
                    "rgb": rgb,
                    "hex": self.rgb_to_hex(rgb),
                    "name": self.get_color_name(rgb)
                })
            
            return {
                "dominant_color": {
                    "rgb": dominant_color,
                    "hex": self.rgb_to_hex(dominant_color),
                    "name": self.get_color_name(dominant_color)
                },
                "palette": colors
            }
        except Exception as e:
            print(f"Error extracting colors: {e}")
            return {
                "dominant_color": None,
                "palette": []
            }
    
    def generate_complementary_colors(self, hex_color):
        """
        Generate complementary color scheme from a base color
        
        Args:
            hex_color: Base color in hex format (e.g., "#FF5733")
            
        Returns:
            List of complementary colors
        """
        # Convert hex to RGB
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        # Convert to HSV
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        
        colors = []
        
        # Complementary (opposite hue - 180 degrees)
        comp_h = (h + 0.5) % 1.0
        comp_rgb = colorsys.hsv_to_rgb(comp_h, s, v)
        colors.append({
            "type": "complementary",
            "hex": self.rgb_to_hex(tuple(int(c * 255) for c in comp_rgb)),
            "name": "Complementary"
        })
        
        # Analogous 1 (30 degrees clockwise)
        analog1_h = (h + 0.083) % 1.0
        analog1_rgb = colorsys.hsv_to_rgb(analog1_h, s, v)
        colors.append({
            "type": "analogous",
            "hex": self.rgb_to_hex(tuple(int(c * 255) for c in analog1_rgb)),
            "name": "Analogous 1"
        })
        
        # Analogous 2 (30 degrees counter-clockwise)
        analog2_h = (h - 0.083) % 1.0
        analog2_rgb = colorsys.hsv_to_rgb(analog2_h, s, v)
        colors.append({
            "type": "analogous",
            "hex": self.rgb_to_hex(tuple(int(c * 255) for c in analog2_rgb)),
            "name": "Analogous 2"
        })
        
        # Triadic 1 (120 degrees)
        triad1_h = (h + 0.333) % 1.0
        triad1_rgb = colorsys.hsv_to_rgb(triad1_h, s, v)
        colors.append({
            "type": "triadic",
            "hex": self.rgb_to_hex(tuple(int(c * 255) for c in triad1_rgb)),
            "name": "Triadic 1"
        })
        
        # Triadic 2 (240 degrees)
        triad2_h = (h + 0.666) % 1.0
        triad2_rgb = colorsys.hsv_to_rgb(triad2_h, s, v)
        colors.append({
            "type": "triadic",
            "hex": self.rgb_to_hex(tuple(int(c * 255) for c in triad2_rgb)),
            "name": "Triadic 2"
        })
        
        return colors