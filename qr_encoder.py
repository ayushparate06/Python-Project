"""
QR Code Encoder Module
Uses python-qrcode library to generate QR codes from text data.
"""

import qrcode
from PIL import Image
import os
from typing import Optional, Tuple


class QREncoder:
    """
    A class to encode text data into QR codes.
    """
    
    def __init__(self, box_size: int = 10, border: int = 4):
        """
        Initialize the QR encoder.
        
        Args:
            box_size: Size of each box in pixels
            border: Border size in boxes
        """
        self.box_size = box_size
        self.border = border
        
    def generate_qr_code(self, data: str, 
                        output_path: str = "qrcode.png",
                        error_correction: str = 'M') -> bool:
        """
        Generate a QR code from the given data.
        
        Args:
            data: Text data to encode
            output_path: Path to save the QR code image
            error_correction: Error correction level ('L', 'M', 'Q', 'H')
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Error correction levels
            error_correct = {
                'L': qrcode.constants.ERROR_CORRECT_L,  # ~7% correction
                'M': qrcode.constants.ERROR_CORRECT_M,  # ~15% correction
                'Q': qrcode.constants.ERROR_CORRECT_Q,  # ~25% correction
                'H': qrcode.constants.ERROR_CORRECT_H   # ~30% correction
            }
            
            # Create QR code instance
            qr = qrcode.QRCode(
                version=1,  # controls size of QR code
                error_correction=error_correct.get(error_correction, qrcode.constants.ERROR_CORRECT_M),
                box_size=self.box_size,
                border=self.border,
            )
            
            # Add data and optimize
            qr.add_data(data)
            qr.make(fit=True)
            
            # Create image
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Save image
            img.save(output_path)
            print(f"QR code saved to: {output_path}")
            return True
            
        except Exception as e:
            print(f"Error generating QR code: {e}")
            return False
    
    def generate_qr_with_logo(self, data: str, 
                            logo_path: str,
                            output_path: str = "qrcode_with_logo.png") -> bool:
        """
        Generate a QR code with a logo in the center.
        
        Args:
            data: Text data to encode
            logo_path: Path to the logo image
            output_path: Path to save the QR code image
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Generate basic QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo
                box_size=self.box_size,
                border=self.border,
            )
            
            qr.add_data(data)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
            
            # Add logo if provided
            if os.path.exists(logo_path):
                logo = Image.open(logo_path)
                
                # Calculate logo size (about 1/5 of QR code size)
                qr_width, qr_height = img.size
                logo_size = min(qr_width, qr_height) // 5
                
                # Resize logo
                logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
                
                # Calculate position to center the logo
                pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
                
                # Paste logo
                img.paste(logo, pos)
            
            img.save(output_path)
            print(f"QR code with logo saved to: {output_path}")
            return True
            
        except Exception as e:
            print(f"Error generating QR code with logo: {e}")
            return False
    
    def batch_generate(self, data_list: list, 
                       output_dir: str = "qr_codes",
                       prefix: str = "qr") -> int:
        """
        Generate multiple QR codes from a list of data.
        
        Args:
            data_list: List of text data to encode
            output_dir: Directory to save QR codes
            prefix: Prefix for filename
            
        Returns:
            int: Number of successfully generated QR codes
        """
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        success_count = 0
        for i, data in enumerate(data_list, 1):
            filename = f"{prefix}_{i}.png"
            output_path = os.path.join(output_dir, filename)
            
            if self.generate_qr_code(data, output_path):
                success_count += 1
        
        print(f"Generated {success_count}/{len(data_list)} QR codes")
        return success_count


def demo_encoder():
    """Demonstration of the QR encoder functionality."""
    encoder = QREncoder()
    
    # Basic QR code
    print("Generating basic QR code...")
    encoder.generate_qr_code("https://www.example.com", "basic_qr.png")
    
    # QR code with different error correction
    print("Generating QR code with high error correction...")
    encoder.generate_qr_code("Important data with high error correction", 
                           "high_correction_qr.png", error_correction='H')
    
    # Batch generation
    print("Generating batch QR codes...")
    urls = [
        "https://www.google.com",
        "https://www.github.com",
        "https://www.stackoverflow.com"
    ]
    encoder.batch_generate(urls, "batch_qr_codes", "url")


if __name__ == "__main__":
    demo_encoder()
