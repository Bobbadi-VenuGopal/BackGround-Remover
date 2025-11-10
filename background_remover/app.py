import streamlit as st
from PIL import Image
import io
from rembg import remove

st.set_page_config(page_title="Background Remover", layout="centered")

st.title("Background Remover")
st.write("Upload a photo and this app will remove its background using the rembg (U^2-Net) model.")

uploaded_file = st.file_uploader("Choose an image...", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Read input bytes
    input_bytes = uploaded_file.read()

    try:
        with st.spinner("Removing background..."):
            result_bytes = remove(input_bytes)

        # Open original and result images
        original = Image.open(io.BytesIO(input_bytes)).convert("RGBA")
        result = Image.open(io.BytesIO(result_bytes)).convert("RGBA")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Original")
            st.image(original, use_column_width=True)
        with col2:
            st.subheader("Background removed")
            st.image(result, use_column_width=True)

        # Prepare download
        buf = io.BytesIO()
        result.save(buf, format="PNG")
        buf.seek(0)

        st.download_button(
            label="Download PNG (transparent)",
            data=buf,
            file_name="no_bg.png",
            mime="image/png",
        )

    except Exception as e:
        st.error(f"An error occurred while removing the background: {e}")
        raise
else:
    st.info("Upload an image to get started. Recommended formats: PNG, JPG, JPEG.")
