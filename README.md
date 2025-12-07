# 🎨 AI Image Generator

A beautiful web application that transforms text descriptions into stunning AI-generated images using HuggingFace's FLUX.1-schnell model and Streamlit.

![AI Image Generator](https://img.shields.io/badge/AI-Image%20Generator-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)

## ✨ Features

- 🎨 **Text-to-Image Generation** - Transform any text prompt into beautiful images
- ⚡ **Fast Generation** - Get results in 3-5 seconds using FLUX.1-schnell
- 🎯 **High Quality** - Produces photorealistic and artistic images
- 💡 **Example Prompts** - Built-in examples to get you started
- 📥 **Download Images** - Save your generated images as PNG files
- 🎭 **User-Friendly UI** - Clean, modern interface with gradient designs
- 🔒 **Secure** - API tokens stored securely in environment variables
- ⚠️ **Error Handling** - Comprehensive error messages and troubleshooting

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A HuggingFace account (free)
- HuggingFace API token with **Write permissions**

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/CodeCubCA/ai-image-generator-chace.git
   cd ai-image-generator-chace
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your HuggingFace API token:**

   a. Go to [HuggingFace Settings > Tokens](https://huggingface.co/settings/tokens)

   b. Click "Create new token"

   c. **IMPORTANT:** Select "Write" permissions (or at minimum check "Make calls to the serverless Inference API")

   d. Copy your token

   e. Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```

   f. Edit `.env` and add your token:
   ```env
   HUGGINGFACE_TOKEN=hf_YourActualTokenHere
   ```

### Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🎯 Usage

1. **Enter a prompt** - Describe the image you want to generate
2. **Click "Generate Image"** - Wait 5-10 seconds for the AI to create your image
3. **View your image** - The generated image will appear below
4. **Download** - Click the download button to save your image

### Example Prompts

- "A majestic dragon flying over a medieval castle at sunset, digital art, vibrant colors, highly detailed"
- "A serene Japanese garden with cherry blossoms, koi pond, traditional bridge, soft morning light"
- "Futuristic city skyline at night with neon lights, flying cars, cyberpunk aesthetic"
- "A cozy cottage in a snowy forest, smoke from chimney, warm lights in windows, oil painting"

### Tips for Better Results

- ✅ Be specific and descriptive
- ✅ Include art style (photorealistic, oil painting, digital art, etc.)
- ✅ Mention lighting and mood
- ✅ Describe colors and composition
- ✅ Add quality keywords (highly detailed, 4K, award-winning, etc.)

## 🛠️ Technical Details

### Technology Stack

- **Frontend:** Streamlit
- **AI Model:** black-forest-labs/FLUX.1-schnell
- **API:** HuggingFace Inference API
- **Language:** Python 3.8+

### Dependencies

- `streamlit>=1.28.0` - Web framework
- `python-dotenv>=1.0.0` - Environment variable management
- `Pillow>=10.0.0` - Image processing
- `huggingface_hub>=0.19.0` - HuggingFace API client

### Project Structure

```
ai-image-generator/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Template for environment variables
├── .gitignore            # Git ignore file
├── README.md             # This file
└── img/                  # Screenshots folder (optional)
```

## ⚠️ Troubleshooting

### "API Token Not Found"
- Make sure you created a `.env` file (not `.env.example`)
- Check that your token is on the line: `HUGGINGFACE_TOKEN=your_token_here`
- Restart the Streamlit app after creating `.env`

### "Authentication Error"
- Your token must have **Write permissions**
- Read-only tokens will NOT work with the Inference API
- Create a new token at [HuggingFace Settings](https://huggingface.co/settings/tokens)

### "Rate Limit Reached"
- Free tier has rate limits (approximately 1,000 requests/day)
- Wait a few minutes before trying again
- Consider upgrading to [HuggingFace Pro](https://huggingface.co/pricing) for higher limits

### "Model Error" or "404"
- The model might be temporarily unavailable
- Try alternative models by changing `MODEL_NAME` in `app.py`:
  - `stabilityai/stable-diffusion-xl-base-1.0`
  - `runwayml/stable-diffusion-v1-5`

## 🎨 Alternative Models

You can change the model by editing the `MODEL_NAME` variable in `app.py`:

```python
# Fast and high-quality (recommended)
MODEL_NAME = "black-forest-labs/FLUX.1-schnell"

# Stable Diffusion XL (high quality)
MODEL_NAME = "stabilityai/stable-diffusion-xl-base-1.0"

# Stable Diffusion v1.5 (classic, reliable)
MODEL_NAME = "runwayml/stable-diffusion-v1-5"
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 👨‍💻 Author

**Chace Liu**
- GitHub: [@CodeCubCA](https://github.com/CodeCubCA)
- Website: [chace.codecub.org](https://chace.codecub.org)

## 🙏 Acknowledgments

- [HuggingFace](https://huggingface.co/) for the amazing Inference API
- [Streamlit](https://streamlit.io/) for the beautiful web framework
- [Black Forest Labs](https://huggingface.co/black-forest-labs) for the FLUX.1-schnell model

## 📚 Resources

- [HuggingFace Documentation](https://huggingface.co/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [FLUX.1-schnell Model Card](https://huggingface.co/black-forest-labs/FLUX.1-schnell)

---

Made with ❤️ using Python and AI
