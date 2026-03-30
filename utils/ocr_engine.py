import pytesseract
from PIL import Image
import numpy as np

class OCREngine:
    def __init__(self, lang='spa', psm=3):
        self.lang = lang
        self.psm = psm
        self.config = f'--psm {psm} --oem 3'
    
    def process_image(self, image):
        """Extract text from image"""
        text = pytesseract.image_to_string(
            image,
            lang=self.lang,
            config=self.config
        )
        return text
    
    def get_confidence_data(self, image):
        """Get word-level confidence scores"""
        data = pytesseract.image_to_data(
            image,
            lang=self.lang,
            config=self.config,
            output_type=pytesseract.Output.DICT
        )
        return data
