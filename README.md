# Text Extractor

A Python tool for extracting text from multiple images using PaddleOCR. Perfect for processing scanned documents, books, or any image-based text content.

## Features

- **Batch Processing**: Extract text from multiple images at once
- **Multiple Formats**: Supports PNG, JPG, JPEG, BMP, TIFF, GIF
- **Organized Output**: Saves extracted text in separate files in `extracted_texts/` folder
- **Progress Tracking**: Shows processing status for each image
- **Error Handling**: Continues processing even if some images fail
- **Simple Setup**: Easy to use with minimal configuration

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd text-extracter
```

2. Install dependencies using uv:
```bash
uv sync
```

## Usage

### Batch Processing (Recommended)

1. Place all your images in the `images/` folder
2. Run the batch extractor:
```bash
uv run extract.py
```

The script will:
- Find all images in the `images/` folder
- Process each image with PaddleOCR
- Save extracted text to `extracted_texts/` folder
- Show progress for each image

### Single Image Processing

1. Place your image file in the project directory (default: `images.png`)
2. Run the single image script:
```bash
uv run main.py
```

## File Structure

```
text-extracter/
├── images/              # Put your input images here
│   ├── document1.jpg
│   ├── scan2.png
│   └── page3.tiff
├── extracted_texts/     # Extracted text files (auto-created)
│   ├── document1.txt
│   ├── scan2.txt
│   └── page3.txt
├── extract.py          # Batch processing script
├── main.py             # Single image processing script
└── pyproject.toml      # Project configuration
```

## Customization

- **Change language**: Modify `lang='en'` in the scripts to support other languages
- **Different image folder**: Change `image_folder = "images/"` in `extract.py`
- **Output folder**: Modify `output_folder = "extracted_texts/"` in `extract.py`

## Dependencies

- PaddleOCR >= 3.2.0
- PaddlePaddle >= 3.2.0

## Example Output

```
Found 3 images to process

Processing: images/document1.jpg
✓ Text saved to: extracted_texts/document1.txt
  Extracted 15 text lines

Processing: images/scan2.png
✓ Text saved to: extracted_texts/scan2.txt
  Extracted 8 text lines

All images processed!
```

## License

This project is open source and available under the MIT License.
