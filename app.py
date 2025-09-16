# app.py
import streamlit as st
import google.generativeai as genai

# --- Page and Model Configuration ---

# Set the page configuration
st.set_page_config(
    page_title="Sentiment Analyzer",
    page_icon="🎬",
    layout="centered"
)

# Configure the Gemini API with the secret key
# This uses the standard Streamlit secrets management
try:
    genai.configure(api_key=st.secrets["google_api_key"])
except (KeyError, AttributeError):
    st.error("Your Google API key is missing or invalid. Please check your .streamlit/secrets.toml file.")
    st.stop()


# --- Core Analysis Function ---

def get_sentiment(review_text: str) -> str:
    """
    Analyzes the sentiment of a movie review using the Gemini model.
    Handles potential API errors gracefully.
    """
    # The prompt template provided by the user
    prompt = f"""
I want to determine the sentiment of the following movie review as positive, negative, or neutral. Please provide only the sentiment category.

---
{review_text}
---
"""
    try:
        model = genai.GenerativeModel('gemini-1.5-pro-latest')
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        # Provide a user-friendly error message for common issues like quota errors
        st.error(f"Error: Could not contact the AI model. This might be due to a rate limit or other API issue. Details: {e}")
        return None


# --- Streamlit App UI ---

st.title("🎬 Movie Review Sentiment Analyzer")
st.markdown(
    "Paste a movie review below to determine if its sentiment is positive, negative, or neutral. This app uses the Google Gemini model."
)

# Example review from the user's prompt
example_review = (
    "Such a feel good movie. Funny and took me back to when I was 15. I was scared they would mess up the sequel but they did it right !"
)

# Text area for user input
user_input = st.text_area(
    "Enter the movie review:",
    value=example_review,
    height=150,
)

# Button to trigger the analysis
if st.button("Analyze Sentiment", type="primary"):
    if user_input and user_input.strip():
        with st.spinner("🤖 The AI is thinking..."):
            sentiment = get_sentiment(user_input)
            
            if sentiment:
                st.subheader("Sentiment Result")
                # Display the result with a corresponding emoji and color
                if "Positive" in sentiment:
                    st.success(f"**{sentiment}** 👍")
                elif "Negative" in sentiment:
                    st.error(f"**{sentiment}** 👎")
                else: # Neutral
                    st.warning(f"**{sentiment}** 😐")
    else:
        st.warning("Please enter a movie review to analyze.")