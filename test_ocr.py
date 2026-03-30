#!/usr/bin/env python3
"""
Quick test script to verify Tesseract installation and OCR functionality
"""

import sys
from pathlib import Path

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import streamlit
        print("✅ Streamlit installed")
    except ImportError:
        print("❌ Streamlit not found. Run: pip install streamlit")
        return False
    
    try:
        import pytesseract
        print("✅ pytesseract installed")
    except ImportError:
        print("❌ pytesseract not found. Run: pip install pytesseract")
        return False
    
    try:
        from PIL import Image
        print("✅ Pillow installed")
    except ImportError:
        print("❌ Pillow not found. Run: pip install Pillow")
        return False
    
    try:
        import Levenshtein
        print("✅ python-Levenshtein installed")
    except ImportError:
        print("❌ python-Levenshtein not found. Run: pip install python-Levenshtein")
        return False
    
    return True

def test_tesseract():
    """Test if Tesseract is installed and accessible"""
    print("\nTesting Tesseract OCR...")
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        print(f"✅ Tesseract version: {version}")
        
        # Test languages
        langs = pytesseract.get_languages()
        print(f"✅ Available languages: {', '.join(langs)}")
        
        if 'spa' in langs:
            print("✅ Spanish language data installed")
        else:
            print("⚠️  Spanish language data not found. Install tesseract-ocr-spa")
        
        return True
    except Exception as e:
        print(f"❌ Tesseract error: {e}")
        print("\nPlease install Tesseract OCR:")
        print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("  macOS: brew install tesseract")
        print("  Linux: sudo apt-get install tesseract-ocr tesseract-ocr-spa")
        return False

def test_sample_ocr():
    """Test OCR on a sample if available"""
    print("\nTesting OCR functionality...")
    sample_dir = Path("sample_images")
    
    if not sample_dir.exists() or not any(sample_dir.glob("*.png")):
        print("⚠️  No sample images found in sample_images/")
        print("   Add some images to test OCR functionality")
        return True
    
    try:
        import pytesseract
        from PIL import Image
        
        sample_image = next(sample_dir.glob("*.png"))
        print(f"Testing with: {sample_image.name}")
        
        image = Image.open(sample_image)
        text = pytesseract.image_to_string(image, lang='spa')
        
        print(f"✅ OCR successful! Extracted {len(text)} characters")
        print(f"Preview: {text[:100]}...")
        
        return True
    except Exception as e:
        print(f"❌ OCR test failed: {e}")
        return False

def main():
    print("=" * 60)
    print("RenAIssance OCR Demo - Installation Test")
    print("=" * 60)
    
    all_ok = True
    
    all_ok &= test_imports()
    all_ok &= test_tesseract()
    all_ok &= test_sample_ocr()
    
    print("\n" + "=" * 60)
    if all_ok:
        print("✅ All tests passed! You're ready to run the app.")
        print("\nRun: streamlit run app.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)
    print("=" * 60)

if __name__ == "__main__":
    main()
