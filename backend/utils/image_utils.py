from PIL import Image
import os

class ImageUtils:
    """Utility functions for image processing"""
    
    @staticmethod
    def resize_image(image_path, max_size=1024):
        """
        Resize image while maintaining aspect ratio
        
        Args:
            image_path: Path to image file
            max_size: Maximum dimension (width or height)
            
        Returns:
            Resized PIL Image object
        """
        img = Image.open(image_path)
        img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        return img
    
    @staticmethod
    def convert_to_rgb(image_path):
        """
        Convert image to RGB format (needed for some operations)
        
        Args:
            image_path: Path to image file
            
        Returns:
            PIL Image object in RGB mode
        """
        img = Image.open(image_path)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        return img
    
    @staticmethod
    def compress_image(image_path, output_path, quality=85):
        """
        Compress image to reduce file size
        
        Args:
            image_path: Input image path
            output_path: Output image path
            quality: JPEG quality (1-95, higher = better quality)
        """
        img = Image.open(image_path)
        img.save(output_path, optimize=True, quality=quality)
        print(f"Compressed image saved to: {output_path}")
    
    @staticmethod
    def create_thumbnail(image_path, output_path, size=(256, 256)):
        """
        Create thumbnail of image
        
        Args:
            image_path: Input image path
            output_path: Output thumbnail path
            size: Thumbnail size as (width, height) tuple
        """
        img = Image.open(image_path)
        img.thumbnail(size, Image.Resampling.LANCZOS)
        img.save(output_path)
        print(f"Thumbnail created: {output_path}")
    
    @staticmethod
    def get_image_info(image_path):
        """
        Get information about an image
        
        Args:
            image_path: Path to image file
            
        Returns:
            Dictionary with image information
        """
        img = Image.open(image_path)
        
        return {
            "format": img.format,
            "mode": img.mode,
            "size": img.size,
            "width": img.width,
            "height": img.height,
            "file_size_kb": os.path.getsize(image_path) / 1024
        }
    
    @staticmethod
    def ensure_max_size(image_path, output_path, max_width=1024, max_height=1024):
        """
        Ensure image doesn't exceed maximum dimensions
        
        Args:
            image_path: Input image path
            output_path: Output image path
            max_width: Maximum width
            max_height: Maximum height
        """
        img = Image.open(image_path)
        
        # Check if resizing is needed
        if img.width > max_width or img.height > max_height:
            img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
            img.save(output_path)
            print(f"Image resized and saved to: {output_path}")
        else:
            # Just copy if no resize needed
            img.save(output_path)
            print(f"Image copied to: {output_path}")