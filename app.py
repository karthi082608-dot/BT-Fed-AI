<<<<<<< HEAD

import streamlit as st
from PIL import Image
import numpy as np

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="BT Fed AI",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #071426;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #0D2038;
}

h1, h2, h3 {
    color: #35D5E8;
}

p, label {
    color: #D5E3F0;
}

.stButton > button {
    background-color: #087F9C;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
}

.stButton > button:hover {
    background-color: #10A9C2;
    color: white;
}

.metric-card {
    background-color: #102A45;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #1B5572;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MODEL LOADING
# ==========================================

MODEL_PATH = "NonIID_Global_Model.keras"

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_PATH)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🧠 BT Fed AI")

st.sidebar.write(
    "Collaborative Brain Tumor Analysis"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "MRI Analysis",
        "FL Architecture",
        "Performance",
        "About"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🧠 BT Fed AI")

    st.subheader(
        "Collaborative Brain Tumor Analysis "
        "Using Federated Learning"
    )

    st.write(
        "An AI-based research prototype that "
        "uses Transfer Learning and Federated "
        "Learning for Brain MRI Classification."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric-card">'
            '<h2>4</h2><p>MRI Classes</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="metric-card">'
            '<h2>4</h2><p>Simulated Clients</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="metric-card">'
            '<h2>FedAvg</h2><p>Aggregation</p></div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("Project Overview")

    st.write("""
    - Transfer Learning using EfficientNetB0.
    - Federated Learning with four simulated clients.
    - Non-IID data distribution.
    - Global model aggregation using FedAvg.
    - Brain MRI image classification.
    """)

    st.info(
        "This application is a research prototype "
        "and is not intended for medical diagnosis."
    )


# ==========================================
#
elif page == "MRI Analysis":

    st.title("🧠 MRI Brain Tumor Analysis")

    st.write(
        "Upload a brain MRI image to classify "
        "it using the trained Non-IID Global Model."
    )

    uploaded_file = st.file_uploader(
        "Upload Brain MRI Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded MRI Image",
            width=300
        )

        if st.button("Analyze MRI"):

            st.info("MRI image uploaded successfully!")

            st.warning(
                "The trained Non-IID Global Model is not "
                "connected yet. Cloud model integration "
                "is required for actual prediction."
            )

    else:

        st.info(
            "Please upload an MRI image to begin analysis."
        )

    st.warning(
        "Research prototype only. This result is not "
        "a medical diagnosis. Consult a qualified "
        "medical professional for interpretation."
    )

# ==========================================
# FL ARCHITECTURE PAGE
# ==========================================

elif page == "FL Architecture":

    st.title("Federated Learning Architecture")

    st.write(
        "The project simulates four clients "
        "participating in Federated Learning."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Client Nodes")

        st.markdown("""
        - Client 1
        - Client 2
        - Client 3
        - Client 4
        """)

    with col2:

        st.subheader("Federated Process")

        st.markdown("""
        1. Local Model Training
        2. Model Weight Sharing
        3. FedAvg Aggregation
        4. Global Model Update
        """)

    st.info(
        "The four clients are simulated on a single "
        "computer. This prototype does not connect "
        "real hospitals or devices."
    )


# ==========================================
# PERFORMANCE PAGE
# ==========================================

elif page == "Performance":

    st.title("Model Performance")

    st.subheader("Non-IID Federated Learning")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Test Accuracy",
            "83.93%"
        )

    with col2:

        st.metric(
            "Test Loss",
            "0.4101"
        )

    st.write(
        "Validation Accuracy after 10 rounds: 83.26%"
    )

    st.divider()

    st.subheader("Classification Categories")

    st.write("""
    - Glioma
    - Meningioma
    - No Tumor
    - Pituitary
    """)

    st.info(
        "Performance values are from the completed "
        "Non-IID model evaluation."
    )


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "About":

    st.title("About BT Fed AI")

    st.write("""
    BT Fed AI is a research prototype developed
    for brain tumor MRI image classification.

    Technologies Used:

    - Python
    - Streamlit
    - TensorFlow
    - EfficientNetB0
    - Transfer Learning
    - Federated Learning
    - FedAvg Aggregation
    - Non-IID Data Distribution
    """)

    st.divider()

    st.subheader("Research Purpose")

    st.write("""
    The project explores how Federated Learning
    can train a shared model using distributed
    client data without directly collecting all
    client images in one central location.
    """)

    st.warning(
        "This system is developed for academic "
        "and research demonstration purposes only."
    )
=======

import streamlit as st
from PIL import Image
import numpy as np
import tensorflow as tf

@st.cache_resource
def load_brain_model():
    model = tf.keras.models.load_model(
        "NonIID_Global_Model.keras"
    )
    return model

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="BT Fed AI",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #071426;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #0D2038;
}

h1, h2, h3 {
    color: #35D5E8;
}

p, label {
    color: #D5E3F0;
}

.stButton > button {
    background-color: #087F9C;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
}

.stButton > button:hover {
    background-color: #10A9C2;
    color: white;
}

.metric-card {
    background-color: #102A45;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #1B5572;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MODEL LOADING
# ==========================================

MODEL_PATH = "NonIID_Global_Model.keras"

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_PATH)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🧠 BT Fed AI")

st.sidebar.write(
    "Collaborative Brain Tumor Analysis"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "MRI Analysis",
        "FL Architecture",
        "Performance",
        "About"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🧠 BT Fed AI")

    st.subheader(
        "Collaborative Brain Tumor Analysis "
        "Using Federated Learning"
    )

    st.write(
        "An AI-based research prototype that "
        "uses Transfer Learning and Federated "
        "Learning for Brain MRI Classification."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric-card">'
            '<h2>4</h2><p>MRI Classes</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="metric-card">'
            '<h2>4</h2><p>Simulated Clients</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="metric-card">'
            '<h2>FedAvg</h2><p>Aggregation</p></div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("Project Overview")

    st.write("""
    - Transfer Learning using EfficientNetB0.
    - Federated Learning with four simulated clients.
    - Non-IID data distribution.
    - Global model aggregation using FedAvg.
    - Brain MRI image classification.
    """)

    st.info(
        "This application is a research prototype "
        "and is not intended for medical diagnosis."
    )


# ==========================================
#
elif page == "MRI Analysis":

    st.title("🧠 MRI Brain Tumor Analysis")

    st.write(
        "Upload a brain MRI image to classify "
        "it using the trained Non-IID Global Model."
    )

    uploaded_file = st.file_uploader(
        "Upload Brain MRI Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded MRI Image",
            width=300
        )

        if st.button("Analyze MRI"):

    try:
        model = load_brain_model()

        processed_image = image.resize((224, 224))

        img_array = np.array(
            processed_image,
            dtype=np.float32
        )

        img_array = np.expand_dims(img_array, axis=0)

        predictions = model.predict(img_array, verbose=0)

        class_names = [
            "Glioma",
            "Meningioma",
            "No Tumor",
            "Pituitary"
        ]

        predicted_index = int(np.argmax(predictions[0]))
        predicted_class = class_names[predicted_index]
        confidence = float(np.max(predictions[0]) * 100)

        st.success("MRI Analysis Completed!")
        st.subheader("Prediction Result")
        st.write("Predicted Class:", predicted_class)

        st.metric(
            "Model Confidence",
            f"{confidence:.2f}%"
        )

    except Exception as e:
        st.error(f"Prediction Error: {e}")

    else:

        st.info(
            "Please upload an MRI image to begin analysis."
        )

    st.warning(
        "Research prototype only. This result is not "
        "a medical diagnosis. Consult a qualified "
        "medical professional for interpretation."
    )

# ==========================================
# FL ARCHITECTURE PAGE
# ==========================================

elif page == "FL Architecture":

    st.title("Federated Learning Architecture")

    st.write(
        "The project simulates four clients "
        "participating in Federated Learning."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Client Nodes")

        st.markdown("""
        - Client 1
        - Client 2
        - Client 3
        - Client 4
        """)

    with col2:

        st.subheader("Federated Process")

        st.markdown("""
        1. Local Model Training
        2. Model Weight Sharing
        3. FedAvg Aggregation
        4. Global Model Update
        """)

    st.info(
        "The four clients are simulated on a single "
        "computer. This prototype does not connect "
        "real hospitals or devices."
    )


# ==========================================
# PERFORMANCE PAGE
# ==========================================

elif page == "Performance":

    st.title("Model Performance")

    st.subheader("Non-IID Federated Learning")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Test Accuracy",
            "83.93%"
        )

    with col2:

        st.metric(
            "Test Loss",
            "0.4101"
        )

    st.write(
        "Validation Accuracy after 10 rounds: 83.26%"
    )

    st.divider()

    st.subheader("Classification Categories")

    st.write("""
    - Glioma
    - Meningioma
    - No Tumor
    - Pituitary
    """)

    st.info(
        "Performance values are from the completed "
        "Non-IID model evaluation."
    )


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "About":

    st.title("About BT Fed AI")

    st.write("""
    BT Fed AI is a research prototype developed
    for brain tumor MRI image classification.

    Technologies Used:

    - Python
    - Streamlit
    - TensorFlow
    - EfficientNetB0
    - Transfer Learning
    - Federated Learning
    - FedAvg Aggregation
    - Non-IID Data Distribution
    """)

    st.divider()

    st.subheader("Research Purpose")

    st.write("""
    The project explores how Federated Learning
    can train a shared model using distributed
    client data without directly collecting all
    client images in one central location.
    """)

    st.warning(
        "This system is developed for academic "
        "and research demonstration purposes only."
    )
>>>>>>> a00544e (Connect Non-IID global model for MRI prediction)
