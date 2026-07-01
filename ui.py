import streamlit as st

from config import get_missing_env_vars, has_image_api_key
from services import generate_image, generate_video


IMAGE_PRESETS = {
    "1024x1024 (square)": (1024, 1024),
    "1536x1024 (landscape)": (1536, 1024),
    "1024x1536 (portrait)": (1024, 1536),
    "1920x1080 (widescreen)": (1920, 1080),
}

VIDEO_PRESETS = {
    "1280x720 (landscape)": (1280, 720),
    "720x1280 (portrait)": (720, 1280),
    "1024x1024 (square)": (1024, 1024),
}


def render_app():
    st.set_page_config(page_title="PK Foundry Image & Video Generator", page_icon="🎨", layout="centered")
    st.title("🎨PK Foundry Image & Video Generator")
    st.caption("Powered by the Microsoft Foundry (Azure AI Foundry) Project SDK")

    missing = get_missing_env_vars()
    if missing:
        st.warning(f"Missing environment variables: {', '.join(missing)}. Set these before generating.")
    if not has_image_api_key():
        st.info("No IMAGE_API_KEY set — image generation will try to reuse VIDEO_API_KEY (same resource assumed).")

    tab_image, tab_video = st.tabs(["🖼️ Image", "🎬 Video"])

    with tab_image:
        img_prompt = st.text_area("Image prompt", placeholder="A watercolor painting of a lighthouse at sunset")

        preset = st.selectbox(
            "Resolution preset",
            [*IMAGE_PRESETS.keys(), "Custom"],
        )

        if preset == "Custom":
            col1, col2 = st.columns(2)
            with col1:
                width = st.number_input("Width (multiple of 16)", min_value=256, max_value=3840, value=1024, step=16)
            with col2:
                height = st.number_input("Height (multiple of 16)", min_value=256, max_value=3840, value=1024, step=16)
        else:
            width, height = IMAGE_PRESETS[preset]
            st.caption(f"{width} x {height}")

        col3, col4 = st.columns(2)
        with col3:
            quality = st.selectbox("Quality", ["low", "medium", "high"], index=2)
        with col4:
            output_format = st.selectbox("Format", ["png", "jpeg"])

        if st.button("Generate image", type="primary", disabled=bool(missing)):
            if not img_prompt.strip():
                st.error("Please enter a prompt.")
            else:
                with st.spinner("Generating image..."):
                    try:
                        image_bytes = generate_image(img_prompt, int(width), int(height), quality, output_format)
                        st.session_state["last_image"] = image_bytes
                        st.session_state["last_image_format"] = output_format
                    except ValueError as e:
                        st.error(f"Invalid size: {e}")
                    except Exception as e:
                        st.error(f"Image generation failed: {e}")

        if "last_image" in st.session_state:
            fmt = st.session_state.get("last_image_format", "png")
            st.image(st.session_state["last_image"], use_container_width=True)
            st.download_button(
                "Download image",
                data=st.session_state["last_image"],
                file_name=f"generated_image.{fmt}",
                mime=f"image/{fmt}",
            )

    with tab_video:
        vid_prompt = st.text_area("Video prompt", placeholder="A cat playing piano in a jazz bar")

        v_preset = st.selectbox(
            "Resolution",
            list(VIDEO_PRESETS.keys()),
        )
        v_width, v_height = VIDEO_PRESETS[v_preset]
        v_seconds = st.slider("Duration (s)", 1, 20, 5)

        if st.button("Generate video", type="primary", disabled=bool(missing)):
            if not vid_prompt.strip():
                st.error("Please enter a prompt.")
            else:
                status_placeholder = st.empty()

                def on_progress(status):
                    status_placeholder.info(f"Job status: {status}")

                with st.spinner("Generating video (this can take 1-5 minutes)..."):
                    try:
                        video_bytes = generate_video(vid_prompt, v_width, v_height, v_seconds, on_progress)
                        st.session_state["last_video"] = video_bytes
                        status_placeholder.success("Video ready!")
                    except Exception as e:
                        st.error(f"Video generation failed: {e}")

        if "last_video" in st.session_state:
            st.video(st.session_state["last_video"])
            st.download_button(
                "Download video",
                data=st.session_state["last_video"],
                file_name="generated_video.mp4",
                mime="video/mp4",
            )
