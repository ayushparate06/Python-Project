"""
QR Code Decoder Module
Uses OpenCV library to decode QR codes from images and webcam feed.
"""

import cv2
import numpy as np
from typing import Optional, Tuple, List
import os


class QRDecoder:
    """
    A class to decode QR codes from images and video streams.
    """
    
    def __init__(self):
        """Initialize the QR decoder."""
        self.detector = cv2.QRCodeDetector()
        
    def decode_from_image(self, image_path: str) -> Optional[str]:
        """
        Decode QR code from an image file.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            str: Decoded data if successful, None otherwise
        """
        try:
            # Read image
            img = cv2.imread(image_path)
            if img is None:
                print(f"Error: Could not read image from {image_path}")
                return None
            
            # Detect and decode
            data, points, _ = self.detector.detectAndDecode(img)
            
            if data:
                print(f"QR Code detected and decoded successfully!")
                print(f"Data: {data}")
                return data
            else:
                print("No QR code detected in the image")
                return None
                
        except Exception as e:
            print(f"Error decoding QR code from image: {e}")
            return None
    
    def decode_with_visualization(self, image_path: str, 
                                 output_path: str = "decoded_result.png") -> Optional[str]:
        """
        Decode QR code and save visualization with detected QR code highlighted.
        
        Args:
            image_path: Path to the input image
            output_path: Path to save the visualization
            
        Returns:
            str: Decoded data if successful, None otherwise
        """
        try:
            # Read image
            img = cv2.imread(image_path)
            if img is None:
                print(f"Error: Could not read image from {image_path}")
                return None
            
            # Detect and decode
            data, points, _ = self.detector.detectAndDecode(img)
            
            # Create visualization
            vis_img = img.copy()
            
            if data and points is not None:
                # Draw bounding box around QR code
                points = points.astype(int)
                cv2.polylines(vis_img, [points], True, (0, 255, 0), 3)
                
                # Add text
                cv2.putText(vis_img, f"Decoded: {data[:50]}...", 
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                           0.8, (0, 255, 0), 2)
                
                print(f"QR Code detected and decoded successfully!")
                print(f"Data: {data}")
            else:
                cv2.putText(vis_img, "No QR Code Detected", 
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                           0.8, (0, 0, 255), 2)
                print("No QR code detected in the image")
            
            # Save visualization
            cv2.imwrite(output_path, vis_img)
            print(f"Visualization saved to: {output_path}")
            
            return data if data else None
            
        except Exception as e:
            print(f"Error decoding QR code with visualization: {e}")
            return None
    
    def decode_from_webcam(self, camera_index: int = 0) -> None:
        """
        Decode QR codes from live webcam feed.
        
        Args:
            camera_index: Index of the camera to use
        """
        try:
            # Initialize webcam
            cap = cv2.VideoCapture(camera_index)
            
            if not cap.isOpened():
                print(f"Error: Could not open camera {camera_index}")
                return
            
            print("QR Code Scanner - Press 'q' to quit")
            print("Point camera at QR code to decode")
            
            while True:
                # Read frame
                ret, frame = cap.read()
                if not ret:
                    print("Error: Could not read frame from camera")
                    break
                
                # Detect and decode
                data, points, _ = self.detector.detectAndDecode(frame)
                
                # Draw visualization
                if data:
                    # Draw bounding box
                    if points is not None:
                        points = points.astype(int)
                        cv2.polylines(frame, [points], True, (0, 255, 0), 3)
                    
                    # Display decoded data
                    cv2.putText(frame, f"Decoded: {data[:50]}...", 
                               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                               0.8, (0, 255, 0), 2)
                    
                    print(f"QR Code detected: {data}")
                else:
                    cv2.putText(frame, "Scanning for QR Code...", 
                               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                               0.8, (255, 255, 255), 2)
                
                # Display frame
                cv2.imshow('QR Code Scanner', frame)
                
                # Check for quit key
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            
        except Exception as e:
            print(f"Error in webcam decoding: {e}")
    
    def batch_decode(self, image_dir: str, 
                    output_file: str = "decoded_results.txt") -> List[Tuple[str, str]]:
        """
        Decode QR codes from all images in a directory.
        
        Args:
            image_dir: Directory containing QR code images
            output_file: File to save decoding results
            
        Returns:
            List of tuples (filename, decoded_data)
        """
        results = []
        
        # Supported image extensions
        supported_extensions = ['.png', '.jpg', '.jpeg', '.bmp', '.tiff']
        
        # Get all image files
        image_files = []
        for file in os.listdir(image_dir):
            if any(file.lower().endswith(ext) for ext in supported_extensions):
                image_files.append(file)
        
        print(f"Found {len(image_files)} images to process")
        
        # Process each image
        for image_file in image_files:
            image_path = os.path.join(image_dir, image_file)
            print(f"Processing: {image_file}")
            
            decoded_data = self.decode_from_image(image_path)
            results.append((image_file, decoded_data if decoded_data else "No QR code detected"))
        
        # Save results to file
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("QR Code Decoding Results\n")
                f.write("=" * 40 + "\n\n")
                
                for filename, data in results:
                    f.write(f"File: {filename}\n")
                    f.write(f"Data: {data}\n")
                    f.write("-" * 40 + "\n")
            
            print(f"Results saved to: {output_file}")
            
        except Exception as e:
            print(f"Error saving results: {e}")
        
        return results
    
    def decode_from_screenshot(self, screenshot_path: str) -> Optional[str]:
        """
        Decode QR code from a screenshot image.
        
        Args:
            screenshot_path: Path to the screenshot file
            
        Returns:
            str: Decoded data if successful, None otherwise
        """
        return self.decode_from_image(screenshot_path)


def demo_decoder():
    """Demonstration of the QR decoder functionality."""
    decoder = QRDecoder()
    
    # Note: This demo requires actual QR code images to work
    print("QR Decoder Demo")
    print("Note: This demo requires QR code images to be present")
    print("Available methods:")
    print("1. decode_from_image(image_path)")
    print("2. decode_with_visualization(image_path)")
    print("3. decode_from_webcam()")
    print("4. batch_decode(image_dir)")
    
    # Uncomment to test webcam (requires camera)
    # decoder.decode_from_webcam()


if __name__ == "__main__":
    demo_decoder()
