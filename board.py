import streamlit as st
from streamlit_drawable_canvas import st_canvas

st.set_page_config(page_title="Whiteboard", layout="centered")
st.title("🖌️ Whiteboard with Eraser")

st.write("Draw using the pen or erase with the eraser tool!")

# Toolbar
tool = st.radio("Tool:", ["Pen", "Eraser"], horizontal=True)
color = st.color_picker("Pen Color", "#000000")
stroke_width = st.slider("Stroke Width", 2, 40, 5)

# Determine drawing mode
if tool == "Pen":
    drawing_mode = "freedraw"
    stroke_color = color
else:
    # Eraser = draw in white to mimic erasing
    drawing_mode = "freedraw"
    stroke_color = "#FFFFFF"  # eraser uses white

canvas_result = st_canvas(
    fill_color="rgba(255, 255, 255, 0)",
    stroke_width=stroke_width,
    stroke_color=stroke_color,
    background_color="#FFFFFF",
    height=400,
    width=600,
    drawing_mode=drawing_mode,
    key="whiteboard",
)

# Controls
col1, col2 = st.columns(2)

with col1:
    if st.button("Clear Whiteboard"):
        st.session_state.whiteboard = None
        st.experimental_rerun()

with col2:
    if canvas_result.image_data is not None:
        st.download_button(
            "Download Drawing",
            data=canvas_result.image_data.tobytes(),
            file_name="drawing.png",
            mime="image/png",
        )
