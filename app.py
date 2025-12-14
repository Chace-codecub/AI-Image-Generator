import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
from PIL import Image
import io

# Load environment variables
load_dotenv()

# Configuration
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
MODEL_NAME = "stabilityai/stable-diffusion-xl-base-1.0"

# Page configuration
st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="centered"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        border: none;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    .title {
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .info-box {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .error-box {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(220, 38, 38, 0.1));
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ef4444;
        margin: 1rem 0;
    }
    .success-box {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(22, 163, 74, 0.1));
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #22c55e;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="title">🎨 AI Image Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Transform your words into stunning images using AI</p>', unsafe_allow_html=True)

# Check if API token is configured
if not HUGGINGFACE_TOKEN:
    st.markdown("""
        <div class="error-box">
            <h3>⚠️ API Token Not Found</h3>
            <p>Please set up your HuggingFace API token:</p>
            <ol>
                <li>Go to <a href="https://huggingface.co/settings/tokens" target="_blank">HuggingFace Settings</a></li>
                <li>Create a new token with "Write" permissions</li>
                <li>Create a <code>.env</code> file in the project directory</li>
                <li>Add: <code>HUGGINGFACE_TOKEN=your_token_here</code></li>
                <li>Restart the application</li>
            </ol>
        </div>
    """, unsafe_allow_html=True)
    st.stop()

# Initialize the HuggingFace Inference Client
@st.cache_resource
def get_inference_client():
    """Initialize and cache the HuggingFace Inference Client"""
    return InferenceClient(token=HUGGINGFACE_TOKEN)

client = get_inference_client()

# Sidebar
with st.sidebar:
    st.markdown("## 🎨 AI Image Generator")
    st.markdown("---")

    # Generation Counter
    if 'generation_count' not in st.session_state:
        st.session_state.generation_count = 0

    st.markdown("### 📊 Stats")
    st.metric("Images Generated", st.session_state.generation_count)
    st.markdown("---")

    # Quick Settings
    st.markdown("### ⚙️ Quick Settings")

    # Image Size
    sidebar_image_size = st.selectbox(
        "Image Size",
        options=["Square (512x512)", "Portrait (512x768)", "Landscape (768x512)", "Large Square (1024x1024)"],
        index=0,
        key="sidebar_image_size"
    )

    # Negative Prompt
    sidebar_negative_prompt = st.text_input(
        "Negative Prompt",
        placeholder="blurry, low quality...",
        key="sidebar_negative_prompt"
    )

    st.markdown("---")

    # Art Style Presets
    st.markdown("### 🎨 Art Style Presets")
    art_styles = {
        "None": "",
        "Anime": "anime style, vibrant colors, Studio Ghibli inspired, detailed illustration, cel shaded",
        "Realistic": "photorealistic, highly detailed, 8K resolution, professional photography, sharp focus",
        "Digital Art": "digital painting, artstation trending, concept art, highly detailed, vibrant colors",
        "Watercolor": "watercolor painting, soft colors, artistic, flowing paint, delicate brush strokes",
        "Oil Painting": "oil painting, classical art, textured brush strokes, canvas texture, artistic masterpiece",
        "Cyberpunk": "cyberpunk style, neon lights, futuristic, sci-fi, dark atmosphere, high tech",
        "Fantasy": "fantasy art, magical, enchanted, epic composition, ethereal, mystical atmosphere"
    }

    selected_style = st.selectbox(
        "Choose Art Style",
        options=list(art_styles.keys()),
        help="Automatically add style-specific keywords to your prompt"
    )

    # Show what the style adds
    if selected_style != "None":
        st.info(f"✨ Style adds: {art_styles[selected_style]}")

    # Ultra Realistic Toggle
    st.markdown("### 🎯 Quality Boost")
    ultra_realistic = st.checkbox(
        "Ultra Realistic Mode",
        value=False,
        help="Automatically enhance your prompt with quality boosters for photorealistic results"
    )

    if ultra_realistic:
        st.success("✨ Prompts will be enhanced with: photorealistic, 8K UHD, highly detailed, professional photography")

    st.markdown("---")

    # Batch Generation
    st.markdown("### 🔢 Batch Generation")
    batch_count = st.slider(
        "Number of Images",
        min_value=1,
        max_value=4,
        value=1,
        help="Generate multiple images at once (may take longer)"
    )

    if batch_count > 1:
        st.info(f"⏱️ Will generate {batch_count} images (approximately {batch_count * 8} seconds)")

    st.markdown("---")

    # Tips & Tricks
    st.markdown("### 💡 Pro Tips")
    with st.expander("Prompting Guide"):
        st.markdown("""
            **Be Specific:**
            - Describe details, colors, mood
            - Mention art style
            - Include lighting info

            **Art Styles:**
            - Photorealistic
            - Oil painting
            - Digital art
            - Watercolor
            - Cartoon/Anime

            **Quality Boosters:**
            - "highly detailed"
            - "4K resolution"
            - "award-winning"
            - "professional"
        """)

    # Image History
    st.markdown("---")
    st.markdown("### 🖼️ Recent Images")

    if 'image_history' not in st.session_state:
        st.session_state.image_history = []

    if st.session_state.image_history:
        # Show last 3 images in sidebar
        for idx, img_data in enumerate(st.session_state.image_history[:3]):
            # Handle both old tuple format and new dict format for backwards compatibility
            if isinstance(img_data, dict):
                img = img_data['image']
                prompt = img_data['prompt']
                style = img_data.get('style', 'None')
            else:
                img, prompt = img_data
                style = 'None'

            with st.expander(f"Image {idx + 1}"):
                st.image(img, use_column_width=True)
                if style != 'None':
                    st.caption(f"🎨 {style}")
                st.caption(prompt[:50] + "..." if len(prompt) > 50 else prompt)
    else:
        st.info("No images generated yet")

    st.markdown("---")

    # Model Information
    with st.expander("ℹ️ Model Info"):
        st.markdown(f"""
            **Model:** `Stable Diffusion XL`

            High-quality text-to-image generation with excellent detail.

            **Features:**
            - High quality outputs
            - Great for all art styles
            - Free tier available
            - Widely used and reliable
        """)

# Model information (kept for backwards compatibility but hidden)
# with st.expander("ℹ️ Model Information"):
#     st.markdown(f"""
#         **Current Model:** `{MODEL_NAME}`
#
#         FLUX.1-schnell is a high-quality, fast text-to-image model that generates stunning images in seconds.
#
#         **Features:**
#         - Fast generation (3-5 seconds)
#         - High quality outputs
#         - Excellent prompt understanding
#         - Free to use (with rate limits)
#
#         **Tips for better results:**
#         - Be specific and descriptive
#         - Include style, mood, and details
#         - Mention art style (e.g., "photorealistic", "oil painting", "digital art")
#         - Describe lighting and colors
#     """)

# Random prompts list
RANDOM_PROMPTS = [
    "A cyberpunk city at sunset with neon lights reflecting on wet streets, highly detailed, 4K",
    "A magical forest with glowing mushrooms and fairy lights, fantasy art, mystical atmosphere",
    "A cute robot reading a book in a cozy library, warm lighting, digital art",
    "An astronaut riding a horse on Mars, red desert landscape, cinematic",
    "A steampunk airship flying over snow-capped mountains, dramatic clouds, golden hour",
    "A cat wearing a wizard hat casting spells, magical sparkles, whimsical digital art",
    "A futuristic sports car racing through a neon tunnel, motion blur, cyberpunk style",
    "A cozy treehouse in autumn forest, warm orange and red leaves, soft lighting",
    "A dragon sleeping peacefully on a pile of ancient books in a library, fantasy illustration",
    "An underwater city with bioluminescent plants and sea creatures, ethereal blue glow",
    "A vintage record store on a rainy night, neon signs, nostalgic atmosphere",
    "A phoenix rising from flames, majestic wings spread, vibrant colors, epic composition"
]

# Main input area
st.markdown("### Enter Your Prompt")

# Initialize prompt value from session state if exists
if 'current_prompt' not in st.session_state:
    st.session_state.current_prompt = ""

# Random prompt button
col_random, col_spacer = st.columns([1, 3])
with col_random:
    if st.button("🎲 Random Prompt", help="Get a creative random prompt!"):
        import random
        st.session_state.current_prompt = random.choice(RANDOM_PROMPTS)

prompt = st.text_area(
    "Describe the image you want to generate:",
    value=st.session_state.current_prompt,
    placeholder="Example: A majestic dragon flying over a medieval castle at sunset, digital art, vibrant colors, highly detailed",
    height=100,
    help="Be descriptive! Include details about style, colors, mood, and composition.",
    key="prompt_input"
)

# Update session state with current prompt value
if prompt != st.session_state.current_prompt:
    st.session_state.current_prompt = prompt

# Example prompts
with st.expander("💡 Example Prompts"):
    examples = [
        "A serene Japanese garden with cherry blossoms, koi pond, and traditional bridge, soft morning light, watercolor style",
        "Futuristic city skyline at night with neon lights, flying cars, cyberpunk aesthetic, highly detailed",
        "A cozy cottage in a snowy forest, smoke from chimney, warm lights in windows, winter wonderland, oil painting",
        "Majestic lion with a golden mane, cinematic lighting, photorealistic, award-winning photography",
        "Abstract geometric patterns in vibrant colors, modern art, 4K resolution"
    ]
    for i, example in enumerate(examples, 1):
        if st.button(f"📝 Example {i}", key=f"example_{i}"):
            st.session_state.selected_prompt = example
            st.rerun()

# Use selected example if available
if 'selected_prompt' in st.session_state and st.session_state.selected_prompt:
    prompt = st.session_state.selected_prompt
    st.session_state.selected_prompt = None

# Use sidebar settings
image_size = sidebar_image_size
negative_prompt = sidebar_negative_prompt

# Parse dimensions
size_map = {
    "Square (512x512)": (512, 512),
    "Portrait (512x768)": (512, 768),
    "Landscape (768x512)": (768, 512),
    "Large Square (1024x1024)": (1024, 1024)
}
width, height = size_map[image_size]

# Advanced Settings (optional overrides)
with st.expander("⚙️ Advanced Settings"):
    st.markdown("""
        <div class="info-box">
            <p><strong>Note:</strong> Settings in the sidebar are applied by default.
            Use this section for additional customization.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Current Size:**")
        st.info(f"{image_size}")
    with col2:
        st.markdown("**Negative Prompt:**")
        if negative_prompt:
            st.info(f"{negative_prompt[:30]}..." if len(negative_prompt) > 30 else negative_prompt)
        else:
            st.info("None")

    st.markdown("""
        <div class="info-box">
            <p><strong>💡 Tips:</strong></p>
            <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                <li><strong>Image Size:</strong> Adjust in sidebar for different aspect ratios</li>
                <li><strong>Negative Prompt:</strong> Add in sidebar to exclude unwanted elements</li>
                <li><strong>Prompt Quality:</strong> Be specific with details, style, and mood</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# Preview enhanced prompt before generation
if prompt.strip():
    preview_prompt = prompt
    if selected_style != "None":
        preview_prompt = f"{prompt}, {art_styles[selected_style]}"
    if ultra_realistic:
        quality_boosters = "photorealistic, 8K UHD, highly detailed, professional photography"
        preview_prompt = f"{preview_prompt}, {quality_boosters}"

    if selected_style != "None" or ultra_realistic:
        with st.expander("🔍 Preview Enhanced Prompt"):
            st.markdown("**Your base prompt:**")
            st.code(prompt, language="")
            st.markdown("**Final prompt that will be sent to AI:**")
            st.code(preview_prompt, language="")

# Generate button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    generate_button = st.button("🎨 Generate Image", type="primary")

# Image generation logic
if generate_button:
    if not prompt.strip():
        st.warning("⚠️ Please enter a prompt to generate an image.")
    else:
        try:
            # Apply prompt enhancements
            enhanced_prompt = prompt

            # Apply Art Style Preset
            if selected_style != "None":
                style_keywords = art_styles[selected_style]
                enhanced_prompt = f"{prompt}, {style_keywords}"

            # Apply Ultra Realistic enhancement if enabled
            if ultra_realistic:
                quality_boosters = "photorealistic, 8K UHD, highly detailed, professional photography, studio lighting, sharp focus, physically-based rendering"
                enhanced_prompt = f"{enhanced_prompt}, {quality_boosters}"

            # Prepare enhanced negative prompt
            enhanced_negative_prompt = negative_prompt
            if ultra_realistic:
                realistic_negatives = "cartoon, anime, painting, sketch, drawing, illustration, CGI, 3D render, unrealistic, low quality, blurry"
                if negative_prompt and negative_prompt.strip():
                    enhanced_negative_prompt = f"{negative_prompt}, {realistic_negatives}"
                else:
                    enhanced_negative_prompt = realistic_negatives

            # Batch Generation
            generated_images = []
            total_time_estimate = batch_count * 8

            progress_bar = st.progress(0)
            status_text = st.empty()

            for i in range(batch_count):
                status_text.markdown(f"🎨 Creating image {i+1}/{batch_count}... ({int((i/batch_count)*100)}%)")
                progress_bar.progress((i + 0.5) / batch_count)

                # Prepare generation parameters
                gen_params = {
                    "prompt": enhanced_prompt,
                    "model": MODEL_NAME,
                    "width": width,
                    "height": height
                }

                if enhanced_negative_prompt and enhanced_negative_prompt.strip():
                    gen_params["negative_prompt"] = enhanced_negative_prompt

                # Generate image using HuggingFace Inference Client
                try:
                    image = client.text_to_image(**gen_params)
                except TypeError:
                    # If model doesn't support these parameters, try basic generation
                    image = client.text_to_image(
                        prompt=enhanced_prompt,
                        model=MODEL_NAME
                    )
                    if i == 0:  # Only show this message once
                        st.info("ℹ️ This model may not support custom size/negative prompts. Generated with default settings.")

                generated_images.append(image)

                # Update progress
                progress_bar.progress((i + 1) / batch_count)

            status_text.markdown(f"✅ Successfully generated {batch_count} image{'s' if batch_count > 1 else ''}!")
            progress_bar.empty()

            # Store images in session state
            if batch_count == 1:
                st.session_state.generated_image = generated_images[0]
                st.session_state.last_prompt = prompt
            else:
                st.session_state.generated_images = generated_images
                st.session_state.last_prompt = prompt
                st.session_state.generated_image = None  # Clear single image

            # Increment generation counter
            st.session_state.generation_count += batch_count

            # Add to image history (keep last 10 images)
            from datetime import datetime
            for img in generated_images:
                image_data = {
                    'image': img,
                    'prompt': prompt,
                    'enhanced_prompt': enhanced_prompt,
                    'style': selected_style,
                    'timestamp': datetime.now()
                }
                st.session_state.image_history.insert(0, image_data)  # Most recent first

            # Limit to 10 images
            if len(st.session_state.image_history) > 10:
                st.session_state.image_history = st.session_state.image_history[:10]

            # Success message
            st.markdown(f"""
                <div class="success-box">
                    ✅ <strong>{batch_count} image{'s' if batch_count > 1 else ''} generated successfully!</strong>
                </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            error_message = str(e)

            # Handle specific error cases
            if "rate limit" in error_message.lower() or "429" in error_message:
                st.markdown("""
                    <div class="error-box">
                        <h4>⏳ Rate Limit Reached</h4>
                        <p>The free tier has rate limits. Please try again in a few moments.</p>
                        <p><strong>Tip:</strong> Consider upgrading to HuggingFace Pro for higher limits.</p>
                    </div>
                """, unsafe_allow_html=True)
            elif "authentication" in error_message.lower() or "401" in error_message or "403" in error_message:
                st.markdown("""
                    <div class="error-box">
                        <h4>🔑 Authentication Error</h4>
                        <p>Your API token may be invalid or doesn't have the correct permissions.</p>
                        <p><strong>Required:</strong> Token must have "Write" permissions or at minimum
                        "Make calls to the serverless Inference API"</p>
                        <p>Please check your token at
                        <a href="https://huggingface.co/settings/tokens" target="_blank">HuggingFace Settings</a></p>
                    </div>
                """, unsafe_allow_html=True)
            elif "model" in error_message.lower() or "404" in error_message:
                st.markdown("""
                    <div class="error-box">
                        <h4>🤖 Model Error</h4>
                        <p>The model might be temporarily unavailable or loading.</p>
                        <p><strong>Alternative:</strong> Try changing the model in the code to:</p>
                        <ul>
                            <li><code>stabilityai/stable-diffusion-xl-base-1.0</code></li>
                            <li><code>runwayml/stable-diffusion-v1-5</code></li>
                        </ul>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="error-box">
                        <h4>❌ Error Generating Image</h4>
                        <p><strong>Details:</strong> {error_message}</p>
                        <p>Please try again or contact support if the issue persists.</p>
                    </div>
                """, unsafe_allow_html=True)

# Display generated image(s)
from datetime import datetime

# Single image display
if 'generated_image' in st.session_state and st.session_state.generated_image:
    st.markdown("---")
    st.markdown("### 🖼️ Generated Image")

    # Display the image
    st.image(
        st.session_state.generated_image,
        caption=f"Prompt: {st.session_state.last_prompt}",
        use_column_width=True
    )

    # Download button
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    img_byte_arr = io.BytesIO()
    st.session_state.generated_image.save(img_byte_arr, format='PNG')
    img_byte_arr = img_byte_arr.getvalue()

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.download_button(
            label="📥 Download Image",
            data=img_byte_arr,
            file_name=f"ai_generated_{timestamp}.png",
            mime="image/png",
            type="secondary"
        )

# Batch images display
elif 'generated_images' in st.session_state and st.session_state.generated_images:
    st.markdown("---")
    st.markdown(f"### 🖼️ Generated Images ({len(st.session_state.generated_images)})")

    # Display images in a grid
    cols_per_row = 2
    num_images = len(st.session_state.generated_images)

    for row in range(0, num_images, cols_per_row):
        cols = st.columns(cols_per_row)
        for col_idx in range(cols_per_row):
            img_idx = row + col_idx
            if img_idx < num_images:
                with cols[col_idx]:
                    st.image(
                        st.session_state.generated_images[img_idx],
                        caption=f"Image {img_idx + 1}",
                        use_column_width=True
                    )

                    # Individual download button
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    img_byte_arr = io.BytesIO()
                    st.session_state.generated_images[img_idx].save(img_byte_arr, format='PNG')
                    img_byte_arr_value = img_byte_arr.getvalue()

                    st.download_button(
                        label=f"📥 Download #{img_idx + 1}",
                        data=img_byte_arr_value,
                        file_name=f"ai_generated_{timestamp}_{img_idx + 1}.png",
                        mime="image/png",
                        key=f"download_{img_idx}"
                    )

    # Display prompt used
    st.info(f"**Prompt:** {st.session_state.last_prompt}")

# ==================== IMAGE HISTORY GALLERY ====================
if st.session_state.image_history:
    st.markdown("---")
    st.markdown("## 🖼️ Image History Gallery")

    # Gallery header with stats and controls
    col_stats, col_clear = st.columns([3, 1])
    with col_stats:
        st.markdown(f"**Total Images:** {len(st.session_state.image_history)} / 10")
    with col_clear:
        if st.button("🗑️ Clear History", help="Delete all images from history"):
            st.session_state.image_history = []
            st.rerun()

    st.markdown("---")

    # Display images in grid (3 columns)
    cols_per_row = 3
    total_images = len(st.session_state.image_history)

    for row_start in range(0, total_images, cols_per_row):
        cols = st.columns(cols_per_row)

        for col_idx in range(cols_per_row):
            img_idx = row_start + col_idx

            if img_idx < total_images:
                img_data = st.session_state.image_history[img_idx]

                # Handle both old tuple format and new dict format
                if isinstance(img_data, dict):
                    img = img_data['image']
                    prompt = img_data['prompt']
                    style = img_data.get('style', 'None')
                    timestamp = img_data.get('timestamp')
                else:
                    img, prompt = img_data
                    style = 'None'
                    timestamp = None

                with cols[col_idx]:
                    # Display image
                    st.image(img, use_column_width=True)

                    # Image info
                    st.markdown(f"**#{total_images - img_idx}**")

                    # Style badge
                    if style != 'None':
                        st.markdown(f"🎨 **Style:** {style}")

                    # Prompt (expandable if long)
                    if len(prompt) > 60:
                        with st.expander("📝 View Prompt"):
                            st.text(prompt)
                    else:
                        st.caption(f"📝 {prompt}")

                    # Timestamp
                    if timestamp:
                        time_str = timestamp.strftime("%I:%M %p")
                        st.caption(f"⏰ {time_str}")

                    # Action buttons
                    btn_col1, btn_col2 = st.columns(2)

                    with btn_col1:
                        # Download button
                        img_byte_arr = io.BytesIO()
                        img.save(img_byte_arr, format='PNG')
                        img_byte_arr_value = img_byte_arr.getvalue()

                        timestamp_str = timestamp.strftime("%Y%m%d_%H%M%S") if timestamp else "image"
                        st.download_button(
                            label="📥 Download",
                            data=img_byte_arr_value,
                            file_name=f"ai_gen_{timestamp_str}_{img_idx}.png",
                            mime="image/png",
                            key=f"gallery_download_{img_idx}",
                            use_container_width=True
                        )

                    with btn_col2:
                        # Regenerate button
                        if st.button("🔄 Reuse", key=f"gallery_regen_{img_idx}", help="Use this prompt again", use_container_width=True):
                            st.session_state.current_prompt = prompt
                            st.rerun()

                    st.markdown("---")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
        <p>Powered by <strong>Stable Diffusion XL</strong> | Built with ❤️ using Streamlit</p>
        <p>Free tier includes rate limits. For unlimited access, upgrade to HuggingFace Pro.</p>
    </div>
""", unsafe_allow_html=True)
