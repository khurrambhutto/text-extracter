# Text Extractor

A simple Python tool for extracting text from images using PaddleOCR.

## Features

- Extract text from images using PaddleOCR
- Support for English text recognition
- Simple and clean code with detailed comments
- Easy to use and modify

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

1. Place your image file in the project directory (default: `images.png`)
2. Run the script:
```bash
uv run main.py
```

The extracted text will be printed to the console.

## Customization

- Change the image file by modifying the `image_path` parameter in `main.py`
- Support for other languages by changing `lang='en'` to your desired language code

## Dependencies

- PaddleOCR >= 3.2.0
- PaddlePaddle >= 3.2.0

## License

This project is open source and available under the MIT License.
