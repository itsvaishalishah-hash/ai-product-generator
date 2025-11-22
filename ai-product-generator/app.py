import streamlit as st
import ai_client  # <--- The new connection
import time # We import time only to simulate a delay

# --- Page Setup ---
st.set_page_config(
    page_title="AI Describer",
    page_icon="🛒",
    layout="centered"
)

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Dropdown for Tone
    tone_options = ["Professional", "Casual", "Enthusiastic", "Humorous"]
    selected_tone = st.selectbox("Choose a Tone", tone_options)
    
    # Slider for Length
    word_count = st.slider("Word Count", min_value=50, max_value=300, value=150, step=25)
    
    st.divider()
    st.caption("Powered by Google Gemini & Streamlit")

# --- Main Interface ---
st.title("🛒 AI Product Description Generator")
st.markdown("Create compelling product descriptions in seconds using AI.")

st.divider()

# Input Section
product_name = st.text_input("Product Name", placeholder="e.g., Noise-Canceling Headphones")
product_features = st.text_area("Key Features", placeholder="e.g., 20-hour battery, active noise cancellation, bluetooth 5.0")

# Columns for secondary inputs
col1, col2 = st.columns(2)
with col1:
    target_audience = st.text_input("Target Audience", placeholder="e.g., Commuters")
with col2:
    product_category = st.text_input("Product Category", placeholder="e.g., Electronics")

st.divider()

# Output Section
submit_button = st.button("Generate Description", type="primary")

if submit_button:
    # 1. Validation: Ensure critical fields are not empty
    if not product_name or not product_features:
        st.error("❌ Please fill in both Product Name and Key Features.")
    
    else:
        # 2. Prepare the inputs
        # We combine the audience and category to give the AI more context
        # Example: "Hikers (Category: Backpacks)"
        combined_audience = f"{target_audience} (Category: {product_category})"
        
        # 3. Visual Feedback (The Spinner)
        with st.spinner("AI is thinking..."):
            
            # 4. The Call (Talking to the Brain)
            response = ai_client.generate_ad_copy(
                product_name,
                product_features,
                combined_audience,
                selected_tone,
                word_count
            )

        # 5. Display the Result
        # Check if our backend returned an error message
        if "AI Error" in response:
            st.error("🚨 " + response)
        else:
            st.success("Description Generated!")
            st.markdown(response)