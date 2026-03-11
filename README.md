# QR Code Encoder/Decoder Application

A comprehensive Python application for encoding and decoding QR codes using `python-qrcode` and `opencv-python` libraries.

## Features

### Encoder
- Generate QR codes from text data
- Support for different error correction levels (L, M, Q, H)
- Customizable box size and border
- Add logos to QR codes
- Batch generation of multiple QR codes
- Save QR codes as PNG images

### Decoder
- Decode QR codes from image files
- Real-time QR code detection from webcam
- Batch decoding of multiple images
- Visual highlighting of detected QR codes
- Support for multiple image formats (PNG, JPG, JPEG, BMP, TIFF)

### GUI Application
- User-friendly graphical interface
- Separate tabs for encoding and decoding
- Image preview functionality
- Real-time webcam integration
- Status updates and error handling

## Installation

1. Clone or download the project files
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Dependencies
- `qrcode[pil]==7.4.2` - QR code generation
- `opencv-python==4.8.1.78` - QR code detection and decoding
- `Pillow==10.0.1` - Image processing
- `numpy==1.24.3` - Numerical operations

## Usage

### 1. GUI Application

Run the main GUI application:

```bash
python qr_app.py
```

The GUI provides two main tabs:

#### Encoder Tab
- Enter text in the input area
- Choose error correction level (L, M, Q, H)
- Set box size for QR code dimensions
- Optionally add a logo image
- Click "Generate QR Code" to create the QR code
- Use "Save QR Code" to save the generated image

#### Decoder Tab
- Browse and select a QR code image
- Click "Decode" to extract the data
- Or use "Decode from Webcam" for real-time scanning
- View decoded data in the result area
- See visual highlighting of detected QR codes

### 2. Command Line Usage

#### QR Code Encoding

```python
from qr_encoder import QREncoder

# Create encoder instance
encoder = QREncoder()

# Generate basic QR code
encoder.generate_qr_code("https://www.example.com", "qrcode.png")

# Generate with high error correction
encoder.generate_qr_code("Important data", "high_correction.png", error_correction='H')

# Generate with logo
encoder.generate_qr_with_logo("Company data", "logo.png", "qr_with_logo.png")

# Batch generation
urls = ["https://site1.com", "https://site2.com", "https://site3.com"]
encoder.batch_generate(urls, "qr_codes", "url")
```

#### QR Code Decoding

```python
from qr_decoder import QRDecoder

# Create decoder instance
decoder = QRDecoder()

# Decode from image file
data = decoder.decode_from_image("qrcode.png")
print(f"Decoded: {data}")

# Decode with visualization
data = decoder.decode_with_visualization("qrcode.png", "result.png")

# Decode from webcam
decoder.decode_from_webcam()

# Batch decode directory
results = decoder.batch_decode("qr_images/", "results.txt")
```

### 3. Running Demos

Test individual components:

```bash
# Test encoder functionality
python qr_encoder.py

# Test decoder functionality
python qr_decoder.py
```

## Error Correction Levels

- **L (Low)**: ~7% error correction capability
- **M (Medium)**: ~15% error correction capability (default)
- **Q (Quartile)**: ~25% error correction capability
- **H (High)**: ~30% error correction capability

Higher error correction levels allow the QR code to be decoded even if part of it is damaged or obscured, but they result in larger QR codes.

## Supported Image Formats

### Input (for decoding)
- PNG
- JPG/JPEG
- BMP
- TIFF

### Output (for encoding)
- PNG (default)

## Technical Details

### QR Code Structure
QR codes consist of the following components:
- **Position markers**: Large squares in three corners for orientation
- **Alignment patterns**: Smaller squares for alignment
- **Timing patterns**: Alternating black and white modules
- **Data modules**: Encoded information
- **Error correction**: Reed-Solomon error correction codes

### Reed-Solomon Error Correction
QR codes use Reed-Solomon error correction to recover data even if the QR code is partially damaged or obscured. The error correction level determines how much redundant data is included.

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed correctly
2. **Camera Access**: Make sure your camera is not being used by another application
3. **Image Quality**: Use high-quality, well-lit images for better decoding results
4. **Logo Size**: Keep logos small (about 1/5 of QR code size) to maintain readability

### Tips for Best Results

- Use high contrast images (black on white)
- Ensure QR codes are not distorted or skewed
- For webcam decoding, hold the camera steady and ensure good lighting
- When adding logos, use simple designs with high contrast

## Project Structure

```
ayushpython/
├── requirements.txt          # Project dependencies
├── qr_encoder.py            # QR code encoding module
├── qr_decoder.py            # QR code decoding module
├── qr_app.py               # Main GUI application
├── README.md               # This file
└── (generated files)       # QR codes and results
```

## License

This project is for educational purposes. Feel free to use and modify the code for your own projects.

## Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Additional Resources

- [QR Code Specification](https://www.qrcode.com/en/about/specification.html)
- [python-qrcode Documentation](https://python-qrcode.readthedocs.io/)
- [OpenCV QR Code Detection](https://docs.opencv.org/4.x/d2/d6a/classcv_1_1QRCodeDetector.html)
