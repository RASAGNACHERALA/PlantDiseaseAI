import streamlit as st

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="Plant Disease AI",
    page_icon="🌿",
    layout="wide",
)

# ---------------------------
# Custom CSS
# ---------------------------
st.markdown("""
<style>
.main-title{
    text-align:center;
    color:#2E8B57;
    font-size:42px;
    font-weight:bold;
}

.sub-title{
    text-align:center;
    color:gray;
    font-size:20px;
}

.feature-box{
    background-color:#f5f5f5;
    padding:20px;
    border-radius:12px;
    margin-top:15px;
}

.success-box{
    background-color:#d4edda;
    padding:15px;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Sidebar
# ---------------------------
st.sidebar.image(
    "https://img.icons8.com/color/96/plant-under-sun.png",
    width=80
)

st.sidebar.title("🌿 Plant Disease AI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📤 Upload Image",
        "🤖 AI Diagnosis",
        "📊 Dashboard",
        "ℹ About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info(
    """
Project Version: 1.0

Developed using

• Python

• Streamlit

• TensorFlow

• Google Gemini AI
"""
)

# ---------------------------
# HOME PAGE
# ---------------------------
if menu == "🏠 Home":

    st.markdown(
        "<h1 class='main-title'>🌿 Plant Disease AI</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='sub-title'>AI Powered Plant Disease Detection & Treatment Recommendation</p>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1464226184884-fa280b87c399",
            width="stretch"
        )

    with col2:

        st.markdown("## 🌱 Project Overview")

        st.write("""
This AI application helps farmers and gardeners detect plant diseases
using Artificial Intelligence.

### Features

✅ Upload plant leaf image

✅ Detect disease using Deep Learning

✅ AI generated explanation

✅ Treatment suggestions

✅ Prevention tips

✅ Confidence score

✅ Download diagnosis report
""")

        st.success("System Ready")

# ---------------------------
# Upload Page
# ---------------------------
elif menu == "📤 Upload Image":

    st.header("📤 Upload Plant Leaf")

    uploaded_file = st.file_uploader(
        "Choose a plant leaf image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        st.image(uploaded_file, width=400)

        st.success("Image uploaded successfully!")

        st.info("AI Diagnosis will be enabled in the next step.")

# ---------------------------
# AI Diagnosis
# ---------------------------
elif menu == "🤖 AI Diagnosis":

    st.header("🤖 AI Diagnosis")

    st.warning("AI model integration will be added in Step 2.")

    st.write("Future Output:")

    st.code("""
Disease :
Confidence :
Treatment :
Prevention :
""")


# ---------------------------
# Dashboard
# ---------------------------
elif menu == "📊 Dashboard":

    st.header("📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Images Tested", "0")
    col2.metric("Diseases Detected", "0")
    col3.metric("Accuracy", "--")

    st.info("Analytics will appear after predictions.")


# ---------------------------
# About
# ---------------------------
elif menu == "ℹ About":   # ✅ FIXED HERE

    st.header("ℹ About Project")

    st.write("""
### Plant Disease AI

This application is developed as a Final Year Engineering Project.

### Technologies Used

- Python
- Streamlit
- TensorFlow
- Google Gemini AI
- OpenCV
- NumPy
- Pillow

### Objectives

- Detect plant diseases
- Suggest treatments
- Help farmers
- Improve crop productivity
""")

    st.success("Version 1.0")