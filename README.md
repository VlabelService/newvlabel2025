# VLabel - Vinted Label Processor

Automated Vinted shipping label processor for sellers.

## Deploy to Render

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com)

### Quick Setup:

1. Fork/upload this repo to GitHub
2. Connect to Render
3. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --bind 0.0.0.0:$PORT main:app`
   - **Environment Variable**: `SESSION_SECRET=vlabel2025`

## Features

- Gmail integration for Vinted emails
- Automatic label extraction and processing
- Smart cropping for different carriers (DHL, InPost, Poste, UPS)
- Digital label generation
- Multi-language support (IT, EN, FR, ES)

## Tech Stack

- Flask 3.1
- PyMuPDF for PDF processing
- Pillow for image manipulation
- Gunicorn for production server
