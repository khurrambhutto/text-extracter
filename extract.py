from paddleocr import PaddleOCR

# Step 1: Initialize PaddleOCR
ocr = PaddleOCR(lang='en')

# Step 2: Run OCR on the image (this extracts the text)

results = ocr.predict("images.png")

# Step 3: Get the OCR result object (contains all the data)
ocr_result = results[0]

# Step 4: Extract the actual text from the result
text = ocr_result['rec_texts']  # This is where the text is!

# Step 5: Print the text
print('\n'.join(text))