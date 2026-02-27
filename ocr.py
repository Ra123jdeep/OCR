from PIL import Image
import pytesseract

im_file = "D:\OCR-DL\WhatsApp Image 2024-10-13 at 12.01.45_b0418eaa.jpg"

image = Image.open(im_file)
text = pytesseract.image_to_string(image)

print("extracted text:")
print(text)