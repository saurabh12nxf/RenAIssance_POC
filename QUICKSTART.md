# ⚡ Quick Start Guide

## Prerequisites

- Python 3.10 or higher
- Tesseract OCR installed on your system
- Git (for cloning the repository)

## Installation Steps

### 1. Install Tesseract OCR

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. During installation, make sure to select "Spanish" language data
4. Add Tesseract to your PATH (installer option)

**macOS:**
```bash
brew install tesseract
brew install tesseract-lang  # For Spanish support
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-spa
```

### 2. Clone and Setup Project

```bash
# Clone the repository
git clone https://github.com/saurabh12nxf/renaissance-ocr-demo.git
cd renaissance-ocr-demo

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Add Sample Images (Optional)

Copy 2-3 sample images from your RenAIssance dataset to `sample_images/` folder:
- Name them: `buendia_page1.png`, `buendia_page2.png`, `covarrubias_sample.png`

### 4. Run the Application

```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## Testing the App

1. **Upload an image:** Click "Browse files" and select a historical document
2. **Or use samples:** Select from the dropdown if you added sample images
3. **Configure OCR:** Adjust language and PSM mode in the sidebar
4. **Run OCR:** Click the "🚀 Run OCR" button
5. **Evaluate:** Paste ground truth text to see accuracy metrics

## Troubleshooting

### "Tesseract not found" Error

**Windows:**
- Make sure Tesseract is in your PATH
- Or set it manually in your code:
```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

**macOS/Linux:**
```bash
which tesseract  # Should show the path
```

### Import Errors

Make sure you're in the virtual environment and all packages are installed:
```bash
pip install -r requirements.txt --upgrade
```

### Port Already in Use

If port 8501 is busy:
```bash
streamlit run app.py --server.port 8502
```

## Next Steps

1. Test with your own historical documents
2. Experiment with different PSM modes
3. Compare results with ground truth
4. Deploy to Streamlit Cloud (see DEPLOYMENT.md)

## Need Help?

- Check the full README.md for detailed documentation
- See DEPLOYMENT.md for deployment instructions
- Contact: saurabhsingh050806@gmail.com

Happy OCR-ing! 📜✨
