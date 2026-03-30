import streamlit as st
import pytesseract
from PIL import Image
import Levenshtein
import numpy as np
import pandas as pd
from pathlib import Path
import io

# Configure page
st.set_page_config(
    page_title="Historical OCR Demo",
    page_icon="📜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    margin: 0.5rem 0;
}
.error-highlight {
    background-color: #ffcccc;
    padding: 0.2rem;
    border-radius: 0.2rem;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">📜 Historical OCR Demo</h1>', unsafe_allow_html=True)
st.markdown("**OCR System for 17th-Century Spanish Documents**")
st.markdown("*Proof-of-Concept by Saurabh Singh*")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # OCR Language
    ocr_lang = st.selectbox(
        "OCR Language",
        ["spa", "spa+eng", "eng"],
        index=0,
        help="Select Tesseract language model"
    )
    
    # PSM Mode
    psm_mode = st.selectbox(
        "Page Segmentation Mode",
        [3, 6, 11, 13],
        index=0,
        help="3=Fully automatic, 6=Single block, 11=Sparse text, 13=Raw line"
    )
    
    st.markdown("---")
    st.header("📊 Features")
    st.markdown("""
- ✅ Tesseract OCR baseline
- ✅ Real-time processing
- ✅ Error rate calculation (CER/WER)
- ✅ Visual comparison
- ✅ Error pattern analysis
- ✅ Download OCR results

**Technologies:**
- Tesseract 5.0
- Python 3.10+
- Streamlit
""")
    
    st.markdown("---")
    st.markdown("**GitHub:** [View Source Code](https://github.com/saurabh12nxf/RenAIssance_POC)")
    
    st.markdown("---")
    st.header("ℹ️ About")
    st.markdown("""
**Goal:** Demonstrate OCR capabilities on historical Spanish documents and identify areas for improvement.

**Current Performance:**
- Baseline CER: ~45-50%
- Main challenges: Historical typography, ligatures, abbreviations

**Proposed Improvements:**
- Transformer-based models (ViT-RNN, CNN-Transformer, ViT-Transformer)
- LLM post-processing (Gemini/GPT-4)
- Target accuracy: >90% → 95-98%

**Dataset:**
- 1,395 pages from 6 historical documents
- 17th-century Spanish texts
- GSoC 2026 Project
""")

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📁 Upload Document")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Choose a historical document image",
        type=['png', 'jpg', 'jpeg'],
        help="Upload a scanned image of a 17th-century Spanish document"
    )
    
    # Sample images
    st.markdown("**Or try a sample:**")
    
    # Map display names to actual filenames
    sample_mapping = {
        "None": None,
        "Buendia - Page 1": "buendia_page1.png",
        "Buendia - Page 2": "buendia_page2.png",
        "Buendia - Instruccion Page 2": "Buendia - Instruccion_page002.png",
        "Buendia - Instruccion Page 3": "Buendia - Instruccion_page003.png",
        "Buendia - Instruccion Page 4": "Buendia - Instruccion_page004.png"
    }
    
    sample_choice = st.selectbox(
        "Select sample image",
        list(sample_mapping.keys())
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
    elif sample_choice != "None" and sample_mapping[sample_choice]:
        # Load sample image
        sample_path = f"sample_images/{sample_mapping[sample_choice]}"
        if Path(sample_path).exists():
            image = Image.open(sample_path)
        else:
            st.warning(f"Sample image not found: {sample_path}")
            image = None
    else:
        image = None
    
    if image:
        st.image(image, caption="Original Document", use_column_width=True)
        # Image info
        st.info(f"📐 Image size: {image.size[0]} x {image.size[1]} pixels")

with col2:
    st.subheader("📝 OCR Results")
    
    if image:
        # Process button
        if st.button("🚀 Run OCR", type="primary", use_container_width=True):
            with st.spinner("Processing with Tesseract OCR..."):
                # Configure Tesseract
                custom_config = f'--psm {psm_mode} --oem 3'
                
                # Run OCR
                ocr_text = pytesseract.image_to_string(
                    image,
                    lang=ocr_lang,
                    config=custom_config
                )
                
                # Get confidence data
                ocr_data = pytesseract.image_to_data(
                    image,
                    lang=ocr_lang,
                    config=custom_config,
                    output_type=pytesseract.Output.DICT
                )
                
                # Store in session state
                st.session_state['ocr_text'] = ocr_text
                st.session_state['ocr_data'] = ocr_data
                st.session_state['image'] = image
        
        # Display results
        if 'ocr_text' in st.session_state:
            ocr_text = st.session_state['ocr_text']
            
            # Text area with results
            st.text_area(
                "Extracted Text",
                ocr_text,
                height=300,
                help="OCR output from Tesseract"
            )
            
            # Download button
            st.download_button(
                label="📥 Download OCR Text",
                data=ocr_text,
                file_name="ocr_output.txt",
                mime="text/plain"
            )

            # Ground truth comparison
            st.markdown("---")
            st.subheader("🎯 Accuracy Evaluation")
            
            ground_truth = st.text_area(
                "Ground Truth (Optional)",
                height=150,
                help="Paste the correct transcription to calculate accuracy"
            )
            
            if ground_truth:
                # Calculate metrics
                cer = Levenshtein.distance(ocr_text, ground_truth) / len(ground_truth) * 100
                
                # Word-level metrics
                ocr_words = ocr_text.split()
                gt_words = ground_truth.split()
                wer = Levenshtein.distance(' '.join(ocr_words), ' '.join(gt_words)) / len(gt_words) * 100
                
                # Display metrics
                col_m1, col_m2, col_m3 = st.columns(3)
                
                with col_m1:
                    st.metric("Character Error Rate", f"{cer:.1f}%")
                with col_m2:
                    st.metric("Word Error Rate", f"{wer:.1f}%")
                with col_m3:
                    accuracy = max(0, 100 - cer)
                    st.metric("Accuracy", f"{accuracy:.1f}%")
                
                # Error analysis
                if cer > 0:
                    # Visual character-level comparison
                    st.markdown("---")
                    st.markdown("**🔍 Visual Character Comparison:**")
                    st.caption("Red highlighting shows where OCR differs from ground truth")
                    
                    # Create HTML with highlighted differences
                    html_output = "<div style='font-family: monospace; line-height: 2.2; font-size: 15px; background: #f8f9fa; padding: 15px; border-radius: 5px;'>"
                    html_output += "<p style='margin-bottom: 10px;'><strong>Ground Truth:</strong></p><p style='margin-bottom: 20px;'>"
                    
                    max_len = min(300, max(len(ocr_text), len(ground_truth)))
                    ocr_padded = ocr_text + ' ' * (max_len - len(ocr_text))
                    gt_padded = ground_truth + ' ' * (max_len - len(ground_truth))
                    
                    for gt_char, ocr_char in zip(gt_padded[:max_len], ocr_padded[:max_len]):
                        if gt_char != ocr_char:
                            display_char = gt_char if gt_char != ' ' else '␣'
                            html_output += f"<span style='background-color: #ff6b6b; color: white; padding: 2px 4px; border-radius: 3px; font-weight: bold;'>{display_char}</span>"
                        else:
                            html_output += gt_char if gt_char != '\n' else '<br>'
                    
                    html_output += "</p><p style='margin-bottom: 10px;'><strong>OCR Output:</strong></p><p>"
                    
                    for gt_char, ocr_char in zip(gt_padded[:max_len], ocr_padded[:max_len]):
                        if gt_char != ocr_char:
                            display_char = ocr_char if ocr_char != ' ' else '␣'
                            html_output += f"<span style='background-color: #ff6b6b; color: white; padding: 2px 4px; border-radius: 3px; font-weight: bold;'>{display_char}</span>"
                        else:
                            html_output += ocr_char if ocr_char != '\n' else '<br>'
                    
                    html_output += "</p></div>"
                    st.markdown(html_output, unsafe_allow_html=True)
                    
                    st.markdown("---")
                    st.markdown("**📊 Top Error Patterns:**")
                    # Analyze common substitutions
                    errors = []
                    for i, (c1, c2) in enumerate(zip(ocr_text, ground_truth)):
                        if c1 != c2:
                            errors.append(f"'{c2}' → '{c1}'")
                    
                    if errors:
                        error_counts = pd.Series(errors).value_counts().head(10)
                        st.dataframe(error_counts, use_container_width=True)
                        
                        # Show improvement potential
                        st.markdown("---")
                        st.markdown("**💡 Proposed Solution (GSoC 2026):**")
                        st.info(f"""
**Current Baseline (Tesseract):** {cer:.1f}% CER

**Phase 1 - Transformer Models:** ~{max(5, cer * 0.2):.1f}% CER  
→ ViT-RNN, CNN-Transformer, ViT-Transformer  
→ Handles historical typography, ligatures, long s

**Phase 2 - LLM Correction:** ~{max(2, cer * 0.1):.1f}% CER  
→ Gemini 1.5 Pro / GPT-4 / Llama 3  
→ Contextual correction using historical Spanish knowledge

**Target:** 95-98% accuracy on 1,395 pages of 17th-century Spanish texts
                        """)
                
                # Confidence visualization
                if 'ocr_data' in st.session_state:
                    st.markdown("---")
                    st.subheader("🎯 Confidence Analysis")
                    
                    ocr_data = st.session_state['ocr_data']
                    confidences = [int(c) for c in ocr_data['conf'] if str(c).isdigit() and int(c) > 0]
                    
                    if confidences:
                        avg_conf = sum(confidences) / len(confidences)
                        low_conf = len([c for c in confidences if c < 70])
                        
                        col_c1, col_c2 = st.columns(2)
                        with col_c1:
                            st.metric("Average Confidence", f"{avg_conf:.1f}%")
                        with col_c2:
                            st.metric("Low Confidence Words", low_conf)
                        
                        st.caption("💡 Low confidence words (<70%) are prime candidates for LLM correction")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Historical OCR Demo | Built with Streamlit & Tesseract</p>
    <p>© 2025 Saurabh Singh | <a href='https://github.com/saurabh12nxf/RenAIssance_POC'>GitHub</a> | <a href='https://www.linkedin.com/in/saurabh-singh-1696292ab/'>LinkedIn</a></p>
</div>
""", unsafe_allow_html=True)
