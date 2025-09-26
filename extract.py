from paddleocr import PaddleOCR
import os
import glob

# Step 1: Initialize PaddleOCR
ocr = PaddleOCR(lang='en')

# Step 2: Get all image files from images/ folder
image_folder = "images/"
image_extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff', '*.gif']
image_files = []

for extension in image_extensions:
    image_files.extend(glob.glob(os.path.join(image_folder, extension)))
    image_files.extend(glob.glob(os.path.join(image_folder, extension.upper())))

print(f"Found {len(image_files)} images to process")

# Step 3: Process each image
for image_path in image_files:
    print(f"\nProcessing: {image_path}")
    
    try:
        # Run OCR on the image
        results = ocr.predict(image_path)
        
        # Get the OCR result object
        ocr_result = results[0]
        
        # Extract the actual text from the result
        text = ocr_result['rec_texts']
        
        # Create output folder for text files
        output_folder = "extracted_texts/"
        os.makedirs(output_folder, exist_ok=True)
        
        # Create output filename (same name as image but with .txt extension)
        image_name = os.path.splitext(os.path.basename(image_path))[0]
        output_file = os.path.join(output_folder, f"{image_name}.txt")
        
        # Save text to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(text))
        
        print(f"✓ Text saved to: {output_file}")
        print(f"  Extracted {len(text)} text lines")
        
    except Exception as e:
        print(f"✗ Error processing {image_path}: {str(e)}")

print("\nAll images processed!")