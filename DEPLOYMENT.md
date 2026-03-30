# 🚀 Deployment Guide

## Step 1: Prepare Your Repository

```bash
# Initialize git repository
git init
git add .
git commit -m "Initial commit: RenAIssance OCR Demo"

# Create GitHub repository and push
git branch -M main
git remote add origin https://github.com/saurabh12nxf/renaissance-ocr-demo.git
git push -u origin main
```

## Step 2: Add Sample Images

Before deploying, add 2-3 sample images to the `sample_images/` folder:

1. Copy images from your RenAIssance dataset
2. Rename them to match the expected names:
   - `buendia_page1.png`
   - `buendia_page2.png`
   - `covarrubias_sample.png`
3. Commit and push:

```bash
git add sample_images/
git commit -m "Add sample historical documents"
git push
```

## Step 3: Deploy to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Configure deployment:
   - **Repository:** `saurabh12nxf/renaissance-ocr-demo`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click "Deploy"

## Step 4: Configure Tesseract (Important!)

Streamlit Cloud includes Tesseract by default, but you may need to add a `packages.txt` file:

Create `packages.txt` in your repository root:

```
tesseract-ocr
tesseract-ocr-spa
```

Then commit and push:

```bash
git add packages.txt
git commit -m "Add Tesseract packages for deployment"
git push
```

The app will automatically redeploy with the new configuration.

## Step 5: Test Your Deployment

1. Wait for deployment to complete (usually 2-5 minutes)
2. Visit your app URL: `https://[your-app-name].streamlit.app`
3. Test with sample images
4. Verify OCR functionality

## Troubleshooting

### Tesseract Not Found Error

If you see "Tesseract not found", add this to `packages.txt`:
```
tesseract-ocr
tesseract-ocr-spa
libtesseract-dev
```

### Memory Issues

If the app crashes due to memory limits:
- Reduce image sizes before processing
- Add image preprocessing to compress large files

### Slow Performance

- Streamlit Cloud has resource limits
- Consider adding a loading message
- Optimize image processing

## Alternative Deployment Options

### Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT" > Procfile

# Create runtime.txt
echo "python-3.10.12" > runtime.txt

# Deploy
heroku create renaissance-ocr-demo
git push heroku main
```

### Docker

```dockerfile
FROM python:3.10-slim

RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-spa \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t renaissance-ocr .
docker run -p 8501:8501 renaissance-ocr
```

## Post-Deployment

1. Update README.md with your live demo URL
2. Test all features thoroughly
3. Take screenshots for your GSoC proposal
4. Share the link in your application

Good luck with your GSoC 2026 application! 🎓
