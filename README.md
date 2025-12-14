# 🎨 AI Image Generator

A beautiful web application that transforms text descriptions into stunning AI-generated images using HuggingFace's Stable Diffusion XL model and Streamlit.

![AI Image Generator](https://img.shields.io/badge/AI-Image%20Generator-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)

## ✨ Features

### Core Features
- 🎨 **Text-to-Image Generation** - Transform any text prompt into beautiful images using Stable Diffusion XL
- ⚡ **Fast Generation** - Get results in seconds
- 🎯 **High Quality** - Produces photorealistic and artistic images
- 📥 **Download Images** - Save with timestamps

### Advanced Features
- 🎭 **8 Art Style Presets** - Choose from Anime, Realistic, Digital Art, Watercolor, Oil Painting, Cyberpunk, and Fantasy
- 🔍 **Enhanced Prompt Preview** - See exactly what prompt will be sent to the AI before generating
- 🔢 **Batch Generation** - Generate 1-4 images at once with progress tracking
- ✨ **Ultra Realistic Mode** - Automatic prompt enhancement for photorealistic results
- 🎲 **Random Prompt Generator** - 12 creative example prompts
- 🚫 **Negative Prompts** - Exclude unwanted elements from your images
- 📐 **Multiple Image Sizes** - Square, Portrait, Landscape, and Large Square options
- 📊 **Generation Statistics** - Track your image count and view recent history
- 🖼️ **Image History Gallery** - Full gallery with 3-column grid showing last 10 images with download and reuse buttons

### UI/UX Features
- 🎭 **Beautiful Gradient UI** - Glassmorphism effects and smooth animations
- 💡 **Pro Tips** - Built-in prompting guide
- 🔒 **Secure** - API tokens stored safely in environment variables
- ⚠️ **Comprehensive Error Handling** - Detailed troubleshooting messages

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A HuggingFace account (free)
- HuggingFace API token with **Write permissions**

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Chace-codecub/AI-Image-Generator.git
   cd AI-Image-Generator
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

### Basic Usage
1. **Enter a prompt** - Describe the image you want to generate
2. **Click "Generate Image"** - Wait 5-10 seconds for the AI to create your image
3. **View your image** - The generated image will appear below
4. **Download** - Click the download button to save your image with timestamp

### Advanced Features

#### Art Style Presets
Select from 8 different art styles in the sidebar to automatically enhance your prompts:
- **Anime** - Studio Ghibli inspired, vibrant, cel-shaded
- **Realistic** - Professional photography quality, 8K resolution
- **Digital Art** - Trending on Artstation, concept art style
- **Watercolor** - Soft, flowing paint with delicate brush strokes
- **Oil Painting** - Classical canvas texture, artistic masterpiece
- **Cyberpunk** - Neon-lit futuristic, sci-fi atmosphere
- **Fantasy** - Magical, enchanted, ethereal compositions

Each style automatically adds specific keywords to optimize your image generation!

#### Batch Generation
- Use the slider in the sidebar to generate 1-4 images at once
- Progress bar shows real-time generation status
- All images displayed in a grid with individual download buttons

#### Ultra Realistic Mode
- Enable in the sidebar for automatic photorealistic enhancement
- Adds quality boosters: "photorealistic, 8K UHD, highly detailed, professional photography"
- Automatically filters out non-realistic styles via negative prompts

#### Random Prompts
- Click "🎲 Random Prompt" for creative inspiration
- 12 different example prompts covering various themes and styles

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
- **AI Model:** stabilityai/stable-diffusion-xl-base-1.0 (Stable Diffusion XL)
- **API:** HuggingFace Inference API
- **Language:** Python 3.8+

### Dependencies

- `streamlit>=1.28.0` - Web framework
- `python-dotenv>=1.0.0` - Environment variable management
- `Pillow>=10.0.0` - Image processing
- `huggingface_hub>=0.19.0` - HuggingFace API client

### Project Structure

```
AI-Image-Generator/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Template for environment variables
├── .gitignore            # Git ignore file
├── README.md             # This file
└── img/                  # Screenshots folder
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
# Stable Diffusion XL (current, high quality)
MODEL_NAME = "stabilityai/stable-diffusion-xl-base-1.0"

# FLUX.1-schnell (fast and high-quality, requires PRO subscription)
MODEL_NAME = "black-forest-labs/FLUX.1-schnell"

# Stable Diffusion v1.5 (classic, reliable)
MODEL_NAME = "runwayml/stable-diffusion-v1-5"

# Stable Diffusion 2.1 (improved quality)
MODEL_NAME = "stabilityai/stable-diffusion-2-1"
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 👨‍💻 Author

**Chace Liu**
- GitHub: [@Chace-codecub](https://github.com/Chace-codecub)
- Website: [chace.codecub.org](https://chace.codecub.org)

## 🙏 Acknowledgments

- [HuggingFace](https://huggingface.co/) for the amazing Inference API
- [Streamlit](https://streamlit.io/) for the beautiful web framework
- [Stability AI](https://stability.ai/) for the Stable Diffusion XL model

## 📚 Resources

- [HuggingFace Documentation](https://huggingface.co/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Stable Diffusion XL Model Card](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)
- [HuggingFace Pricing](https://huggingface.co/pricing) - Upgrade for unlimited usage

---

Made with ❤️ using Python and AI
