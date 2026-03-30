# 📜 Historical OCR Demo

A proof-of-concept web application demonstrating OCR capabilities for 17th-century Spanish historical documents.

## 🎯 Purpose

This demo showcases OCR technology applied to historical Spanish documents, identifying challenges and proposing improvements:

- Baseline Tesseract OCR performance on historical documents
- Real-time text extraction and accuracy evaluation
- Error pattern analysis
- Foundation for transformer-based improvements

## 🚀 Live Demo

**Try it now:** [https://renaissancepoc-wldq4mt5vedcjymhcscngy.streamlit.app/](https://renaissancepoc-wldq4mt5vedcjymhcscngy.streamlit.app/)

## ✨ Features

- ✅ Upload and process historical document images
- ✅ Real-time OCR with Tesseract
- ✅ Side-by-side image and text comparison
- ✅ Character Error Rate (CER) calculation
- ✅ Word Error Rate (WER) calculation
- ✅ Error pattern visualization
- ✅ Sample historical documents included
- ✅ Download OCR results

## 📊 Results

**Baseline Performance (Tesseract 5.0):**
- Average CER: 45% on 17th-century Spanish documents
- Main challenges: Historical typography, ligatures, abbreviations
- Dataset: 1,395 pages from 6 historical documents

**Proposed Improvement:**
- Transformer models: Target >90% accuracy
- LLM correction: Additional 5-10% boost
- Final target: 95-98% accuracy

## 🛠️ Technologies

- **OCR:** Tesseract 5.0
- **Framework:** Streamlit
- **Language:** Python 3.10+
- **Libraries:** PIL, pytesseract, Levenshtein, plotly

## 📦 Installation

```bash
# Clone repository
git clone https://github.com/saurabh12nxf/RenAIssance_POC.git
cd RenAIssance_POC

# Install dependencies
pip install -r requirements.txt

# Install Tesseract OCR
# Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
# Mac: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr

# Download Spanish language data
# Windows: Install during Tesseract setup
# Mac/Linux: sudo apt-get install tesseract-ocr-spa

# Run application
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
renaissance-ocr-demo/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation
├── .gitignore                  # Git ignore file
├── sample_images/              # Sample historical documents
│   ├── buendia_page1.png
│   ├── buendia_page2.png
│   └── covarrubias_sample.png
├── ground_truth/               # Ground truth texts
│   ├── buendia_page1.txt
│   └── buendia_page2.txt
└── utils/
    ├── ocr_engine.py          # OCR processing
    └── metrics.py             # CER/WER calculation
```

## 🎓 Project Goals

This demo validates a technical approach for improving OCR on historical documents:

- **Project:** Text Recognition with Transformer Models and LLM Integration
- **Applicant:** Saurabh Singh
- **Target:** 95-98% accuracy on 17th-century Spanish documents

**Full Proposal:** [View on GitHub](https://github.com/saurabh12nxf/gsoc-2026-proposal)

## 📧 Contact

- **Email:** saurabhsingh050806@gmail.com
- **GitHub:** [@saurabh12nxf](https://github.com/saurabh12nxf)
- **LinkedIn:** [Saurabh Singh](https://www.linkedin.com/in/saurabh-singh-1696292ab/)
- **Project Repository:** [RenAIssance_POC](https://github.com/saurabh12nxf/RenAIssance_POC)

## 📄 License

MIT License - See LICENSE file for details

---

Built with Streamlit & Tesseract | Historical OCR Demo
