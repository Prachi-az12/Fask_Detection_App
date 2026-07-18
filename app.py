# import streamlit as st
# import numpy as np
# from PIL import Image
# from tensorflow.keras.preprocessing import image as keras_image
# from tensorflow.keras.models import load_model

# # 🎨 Custom Background & Styling
# page_bg = """
# <style>
# [data-testid="stAppViewContainer"] {
#     background-image: linear-gradient(to right, #1f4037, #99f2c8);
#     background-size: cover;
# }
# [data-testid="stHeader"] {
#     background: rgba(0,0,0,0);
# }
# </style>
# """
# st.markdown(page_bg, unsafe_allow_html=True)

# # 🏷️ App Title
# #st.markdown("<h1 style='text-align: center; color: white;'>😷 Face Mask Detection App</h1>", unsafe_allow_html=True)
# st.markdown("""
# <h1 style='text-align: center; color: white;'>
# 😷  Face Mask Detection App  😊
# </h1>
# """, unsafe_allow_html=True)


# # 📌 Sidebar Navigation
# st.sidebar.title("📌 Navigation")
# st.sidebar.info("Upload image or use camera to detect mask.")

# # Load model
# model = load_model("mask_final.keras")




# # Initialize session state for camera
# if "open_camera" not in st.session_state:
#     st.session_state.open_camera = False

# # Helper function for result card
# def result_card(text, color, confidence):
#     st.markdown(f"""
#     <div style="background-color:{color}; padding:15px; border-radius:10px; text-align:center; font-size:20px; color:white;">
#         {text}
#     </div>
#     """, unsafe_allow_html=True)
#     st.progress(int(confidence * 100))

# # 📂 File uploader
# uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "jpeg", "png"])

# if uploaded_file is not None:
#     st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

#     # Preprocess image
#     img = Image.open(uploaded_file)
#     img = img.resize((128, 128))
#     img_array = keras_image.img_to_array(img)
#     img_array = img_array / 255.0   # normalize
#     img_array = np.expand_dims(img_array, axis=0)

#     # Prediction with spinner
#     with st.spinner("Analyzing image... 🧠"):
#         prediction = model.predict(img_array)
#         prob = prediction[0][0]

#     if prob > 0.5:
#         result_card(f"WITHOUT MASK ❌😷 ({prob:.2%})", "#e74c3c", prob)
#     else:
#         result_card(f"WITH MASK ✅😷 ({(1-prob):.2%})", "#27ae60", 1-prob)

# # 📸 Camera control buttons
# col1, col2 = st.columns(2)

# with col1:
#     if st.button("📸 Open Camera"):
#         st.session_state.open_camera = True

# with col2:
#     if st.button("❌ Close Camera"):
#         st.session_state.open_camera = False

# # Camera input
# if st.session_state.open_camera:
#     camera_image = st.camera_input("Click Photo")
#     if camera_image is not None:
#         img = Image.open(camera_image)
#         img = img.resize((128, 128))
#         img_array = keras_image.img_to_array(img)
#         img_array = img_array / 255.0   # normalize
#         img_array = np.expand_dims(img_array, axis=0)

#         with st.spinner("Analyzing photo... 🧠"):
#             prediction = model.predict(img_array)
#             confidence = prediction[0][0]

#         if confidence > 0.5:
#             result_card(f"WITHOUT MASK ❌😷 ({confidence:.2%})", "#e74c3c", confidence)
#         else:
#             result_card(f"WITH MASK ✅😷 ({(1-confidence):.2%})", "#27ae60", 1-confidence)

#         # Close camera after capture (optional)
#         st.session_state.open_camera = False

# # Footer
# st.markdown("<h5 style='text-align: center; color: white;'>Made with ❤️ using Streamlit & TensorFlow</h5>", unsafe_allow_html=True)

import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.preprocessing import image as keras_image
from tensorflow.keras.models import load_model

# 🎨 Custom Background & Styling
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: linear-gradient(to right, #1f4037, #99f2c8);
    background-size: cover;
}
[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# 🏷️ App Title
#st.markdown("<h1 style='text-align: center; color: white;'>😷 Face Mask Detection App</h1>", unsafe_allow_html=True)
st.markdown("""
<h1 style='text-align: center; color: white;'>
😷  Face Mask Detection App  😊
</h1>
""", unsafe_allow_html=True)


# 📌 Sidebar Navigation
st.sidebar.title("📌 Navigation")
st.sidebar.info("Upload image or use camera to detect mask.")


import gdown

# Replace FILE_ID with your actual ID
# url ="https://drive.google.com/file/d/14MZiAhzuPTSBGHQWFC1hA7OmDgquT_XJ/view?usp=drive_link"
# #output = "mask_final.keras"
# # Google Drive वरून डाउनलोड केल्यावर
# output = "mask_final.h5"
# gdown.download(url, output, quiet=False)

# Load model
model = load_model("mask_final.h5")



# Load model
#model = load_model("mask_final.keras")
#model.save("mask_final.h5")





# Initialize session state for camera
if "open_camera" not in st.session_state:
    st.session_state.open_camera = False

# Helper function for result card
def result_card(text, color, confidence):
    st.markdown(f"""
    <div style="background-color:{color}; padding:15px; border-radius:10px; text-align:center; font-size:20px; color:white;">
        {text}
    </div>
    """, unsafe_allow_html=True)
    st.progress(int(confidence * 100))

# 📂 File uploader
uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    # Preprocess image
    img = Image.open(uploaded_file)
    img = img.resize((128, 128))
    img_array = keras_image.img_to_array(img)
    img_array = img_array / 255.0   # normalize
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction with spinner
    with st.spinner("Analyzing image... 🧠"):
        prediction = model.predict(img_array)
        prob = prediction[0][0]

    if prob > 0.5:
        result_card(f"WITHOUT MASK ❌😷 ({prob:.2%})", "#e74c3c", prob)
    else:
        result_card(f"WITH MASK ✅😷 ({(1-prob):.2%})", "#27ae60", 1-prob)

# 📸 Camera control buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("📸 Open Camera"):
        st.session_state.open_camera = True

with col2:
    if st.button("❌ Close Camera"):
        st.session_state.open_camera = False

# Camera input
if st.session_state.open_camera:
    camera_image = st.camera_input("Click Photo")
    if camera_image is not None:
        img = Image.open(camera_image)
        img = img.resize((128, 128))
        img_array = keras_image.img_to_array(img)
        img_array = img_array / 255.0   # normalize
        img_array = np.expand_dims(img_array, axis=0)

        with st.spinner("Analyzing photo... 🧠"):
            prediction = model.predict(img_array)
            confidence = prediction[0][0]

        if confidence > 0.5:
            result_card(f"WITHOUT MASK ❌😷 ({confidence:.2%})", "#e74c3c", confidence)
        else:
            result_card(f"WITH MASK ✅😷 ({(1-confidence):.2%})", "#27ae60", 1-confidence)

        # Close camera after capture (optional)
        st.session_state.open_camera = False

# Footer
st.markdown("<h5 style='text-align: center; color: white;'>Made with ❤️ using Streamlit & TensorFlow</h5>", unsafe_allow_html=True)







