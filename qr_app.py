"""
QR Code Encoder/Decoder GUI Application
A user-friendly GUI application for encoding and decoding QR codes.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
from qr_encoder import QREncoder
from qr_decoder import QRDecoder
import threading


class QRCodeApp:
    """
    Main GUI application for QR code encoding and decoding.
    """
    
    def __init__(self, root):
        """Initialize the application."""
        self.root = root
        self.root.title("QR Code Encoder/Decoder")
        self.root.geometry("800x600")
        
        # Initialize encoder and decoder
        self.encoder = QREncoder()
        self.decoder = QRDecoder()
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        """Create all GUI widgets."""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.encoder_frame = ttk.Frame(self.notebook)
        self.decoder_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.encoder_frame, text='Encoder')
        self.notebook.add(self.decoder_frame, text='Decoder')
        
        # Setup encoder tab
        self.setup_encoder_tab()
        
        # Setup decoder tab
        self.setup_decoder_tab()
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def setup_encoder_tab(self):
        """Setup the encoder tab."""
        # Main frame
        main_frame = ttk.Frame(self.encoder_frame, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Input Data", padding="10")
        input_frame.pack(fill='x', pady=(0, 10))
        
        # Text input
        ttk.Label(input_frame, text="Enter text to encode:").pack(anchor='w')
        self.text_input = scrolledtext.ScrolledText(input_frame, height=5, width=60)
        self.text_input.pack(fill='x', pady=(5, 10))
        
        # Options frame
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding="10")
        options_frame.pack(fill='x', pady=(0, 10))
        
        # Error correction
        ttk.Label(options_frame, text="Error Correction:").grid(row=0, column=0, sticky='w', padx=(0, 10))
        self.error_correction = ttk.Combobox(options_frame, values=['L', 'M', 'Q', 'H'], width=10)
        self.error_correction.set('M')
        self.error_correction.grid(row=0, column=1, sticky='w')
        
        # Box size
        ttk.Label(options_frame, text="Box Size:").grid(row=0, column=2, sticky='w', padx=(20, 10))
        self.box_size = ttk.Spinbox(options_frame, from_=5, to=20, width=10)
        self.box_size.set(10)
        self.box_size.grid(row=0, column=3, sticky='w')
        
        # Logo option
        self.use_logo = tk.BooleanVar()
        logo_check = ttk.Checkbutton(options_frame, text="Add Logo", variable=self.use_logo)
        logo_check.grid(row=1, column=0, sticky='w', pady=(10, 0))
        
        self.logo_path = tk.StringVar()
        logo_entry = ttk.Entry(options_frame, textvariable=self.logo_path, width=40)
        logo_entry.grid(row=1, column=1, columnspan=2, sticky='w', padx=(10, 5), pady=(10, 0))
        
        logo_browse = ttk.Button(options_frame, text="Browse", command=self.browse_logo)
        logo_browse.grid(row=1, column=3, sticky='w', pady=(10, 0))
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill='x', pady=(0, 10))
        
        generate_btn = ttk.Button(buttons_frame, text="Generate QR Code", command=self.generate_qr)
        generate_btn.pack(side='left', padx=(0, 10))
        
        save_btn = ttk.Button(buttons_frame, text="Save QR Code", command=self.save_qr)
        save_btn.pack(side='left')
        
        # Preview frame
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding="10")
        preview_frame.pack(fill='both', expand=True)
        
        self.preview_label = ttk.Label(preview_frame, text="QR Code preview will appear here")
        self.preview_label.pack(expand=True)
        
        self.current_qr_image = None
        self.current_qr_path = None
    
    def setup_decoder_tab(self):
        """Setup the decoder tab."""
        # Main frame
        main_frame = ttk.Frame(self.decoder_frame, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Select Image", padding="10")
        input_frame.pack(fill='x', pady=(0, 10))
        
        # File selection
        file_frame = ttk.Frame(input_frame)
        file_frame.pack(fill='x')
        
        self.image_path = tk.StringVar()
        image_entry = ttk.Entry(file_frame, textvariable=self.image_path, width=50)
        image_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        browse_btn = ttk.Button(file_frame, text="Browse", command=self.browse_image)
        browse_btn.pack(side='left', padx=(0, 10))
        
        decode_btn = ttk.Button(file_frame, text="Decode", command=self.decode_image)
        decode_btn.pack(side='left')
        
        # Webcam button
        webcam_btn = ttk.Button(input_frame, text="Decode from Webcam", command=self.start_webcam)
        webcam_btn.pack(pady=(10, 0))
        
        # Result frame
        result_frame = ttk.LabelFrame(main_frame, text="Decoded Data", padding="10")
        result_frame.pack(fill='x', pady=(0, 10))
        
        self.result_text = scrolledtext.ScrolledText(result_frame, height=5, width=60)
        self.result_text.pack(fill='x')
        
        # Image preview frame
        preview_frame = ttk.LabelFrame(main_frame, text="Image Preview", padding="10")
        preview_frame.pack(fill='both', expand=True)
        
        self.image_preview_label = ttk.Label(preview_frame, text="Image preview will appear here")
        self.image_preview_label.pack(expand=True)
    
    def browse_logo(self):
        """Browse for logo image."""
        file_path = filedialog.askopenfilename(
            title="Select Logo Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
        )
        if file_path:
            self.logo_path.set(file_path)
    
    def browse_image(self):
        """Browse for QR code image."""
        file_path = filedialog.askopenfilename(
            title="Select QR Code Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
        )
        if file_path:
            self.image_path.set(file_path)
            self.load_image_preview(file_path)
    
    def load_image_preview(self, image_path):
        """Load and display image preview."""
        try:
            image = Image.open(image_path)
            # Resize for preview
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            
            self.image_preview_label.configure(image=photo)
            self.image_preview_label.image = photo  # Keep a reference
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image: {e}")
    
    def generate_qr(self):
        """Generate QR code from input text."""
        text = self.text_input.get("1.0", tk.END).strip()
        
        if not text:
            messagebox.showwarning("Warning", "Please enter text to encode")
            return
        
        try:
            self.status_var.set("Generating QR code...")
            self.root.update()
            
            # Get options
            error_correction = self.error_correction.get()
            box_size = int(self.box_size.get())
            
            # Update encoder settings
            self.encoder.box_size = box_size
            
            # Generate QR code
            if self.use_logo.get() and self.logo_path.get():
                # Generate with logo
                success = self.encoder.generate_qr_with_logo(text, self.logo_path.get(), "temp_qr.png")
            else:
                # Generate basic QR code
                success = self.encoder.generate_qr_code(text, "temp_qr.png", error_correction)
            
            if success:
                # Load and display preview
                self.display_qr_preview("temp_qr.png")
                self.current_qr_path = "temp_qr.png"
                self.status_var.set("QR code generated successfully")
            else:
                messagebox.showerror("Error", "Failed to generate QR code")
                self.status_var.set("Failed to generate QR code")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error generating QR code: {e}")
            self.status_var.set("Error generating QR code")
    
    def display_qr_preview(self, image_path):
        """Display QR code preview."""
        try:
            image = Image.open(image_path)
            # Resize for preview
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            
            self.preview_label.configure(image=photo)
            self.preview_label.image = photo  # Keep a reference
            self.current_qr_image = photo
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not display QR code: {e}")
    
    def save_qr(self):
        """Save generated QR code."""
        if not self.current_qr_path:
            messagebox.showwarning("Warning", "Please generate a QR code first")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save QR Code",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                import shutil
                shutil.copy2(self.current_qr_path, file_path)
                messagebox.showinfo("Success", f"QR code saved to {file_path}")
                self.status_var.set(f"QR code saved to {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save QR code: {e}")
    
    def decode_image(self):
        """Decode QR code from selected image."""
        image_path = self.image_path.get()
        
        if not image_path or not os.path.exists(image_path):
            messagebox.showwarning("Warning", "Please select a valid image file")
            return
        
        try:
            self.status_var.set("Decoding QR code...")
            self.root.update()
            
            # Decode with visualization
            decoded_data = self.decoder.decode_with_visualization(image_path, "decoded_result.png")
            
            if decoded_data:
                self.result_text.delete("1.0", tk.END)
                self.result_text.insert("1.0", decoded_data)
                self.status_var.set("QR code decoded successfully")
                
                # Load and display the visualization
                self.load_image_preview("decoded_result.png")
            else:
                self.result_text.delete("1.0", tk.END)
                self.result_text.insert("1.0", "No QR code detected in the image")
                self.status_var.set("No QR code detected")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error decoding QR code: {e}")
            self.status_var.set("Error decoding QR code")
    
    def start_webcam(self):
        """Start webcam decoding in a separate thread."""
        def webcam_thread():
            try:
                self.decoder.decode_from_webcam()
            except Exception as e:
                messagebox.showerror("Error", f"Webcam error: {e}")
        
        # Run webcam in separate thread to avoid blocking GUI
        thread = threading.Thread(target=webcam_thread, daemon=True)
        thread.start()
        
        messagebox.showinfo("Webcam", "Webcam window opened. Close the webcam window to return to the app.")


def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = QRCodeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
