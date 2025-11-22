import google.generativeai as genai
import streamlit as st

# --- PART 1: SETUP ---
# We need a function to configure the AI with the key.
# This checks if the key exists before we try to use it.
def configure_ai():
    try:
        # Streamlit creates a dictionary called st.secrets from your toml file
        api_key = st.secrets["GOOGLE_API_KEY"]
        
        # We hand the key to the Google library
        genai.configure(api_key=api_key)
        return True
        
    except FileNotFoundError:
        # This runs if you forgot to make the .streamlit folder
        print("Error: The .streamlit/secrets.toml file was not found.")
        return False
        
    except KeyError:
        # This runs if the file exists, but the GOOGLE_API_KEY line is missing
        print("Error: The GOOGLE_API_KEY is missing from secrets.toml.")
        return False

# --- PART 2: THE WORKER FUNCTION ---
# This function is the only thing app.py will ever call.
# It takes raw data in, and returns a string out.
def generate_ad_copy(product_name, product_features, target_audience, tone, length):
    """
    Sends a prompt to Google Gemini and returns the generated text.
    """
    
    # 1. Select the model
    # 'gemini-pro' is the standard model for text. 
    # (You might also see 'gemini-1.5-flash' for faster, cheaper results)
    model = genai.GenerativeModel('gemini-flash-latest')

    # 2. Construct the Prompt (The "Order")
    # We use an f-string to inject the user's variables into a script.
    prompt = f"""
    Act as a professional e-commerce copywriter. 
    Write a compelling product description based on the details below.
    
    Product Name: {product_name}
    Key Features: {product_features}
    Target Audience: {target_audience}
    Tone: {tone}
    
    Instructions:
    - Focus on benefits, not just features.
    - Use the specified tone strictly.
    - The description should be approximately {length} words long.
    - Do NOT include any introductory text like "Here is your description". 
    - Just write the description itself.
    """

    # 3. Send the request (The "Waiter" goes to the kitchen)
    try:
        # This line pauses the code while we wait for Google to reply
        response = model.generate_content(prompt)
        
        # We extract just the text from the complex response object
        return response.text
        
    except Exception as e:
        # If the internet is down, or the key is wrong, we catch the crash
        return f"AI Error: {str(e)}"

# --- PART 3: THE TEST BLOCK ---
# This is a special Python pattern. 
# It only runs if you execute THIS file directly.
# It does NOT run if you import this file into app.py.
if __name__ == "__main__":
    print("--- STARTING LOCAL AI TEST ---")
    
    # 1. Run setup
    if configure_ai():
        # 2. Define fake test data
        test_name = "Solar-Powered Backpack"
        test_features = "Charges phone, waterproof, 20L capacity"
        test_audience = "Hikers"
        test_tone = "Adventurous"
        test_length = 100

        print("Sending request to Google...")
        
        # 3. Call the function
        result = generate_ad_copy(test_name, test_features, test_audience, test_tone, test_length)
        
        print("\n--- AI RESPONSE BELOW ---")
        print(result)
        print("--- END OF RESPONSE ---")
    else:
        print("Setup failed. Check your secrets.toml file.")