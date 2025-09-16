import streamlit as st
import openai
from openai import OpenAI
import time

# Set page configuration
st.set_page_config(
    page_title="Motivational Quote Generator",
    page_icon="✨",
    layout="centered"
)

def generate_motivational_quote(input_text, api_key):
    """
    Generate a motivational quote based on the input text using OpenAI's latest API
    """
    try:
        # Initialize OpenAI client with the provided API key
        client = OpenAI(api_key=api_key)
        
        # Create the prompt for generating motivational quote
        prompt = f"""
        Based on the following text: "{input_text}"
        
        Create an inspiring and motivational quote that relates to the theme, emotion, or situation described in the text. 
        The quote should be:
        - Uplifting and positive
        - Relevant to the input text
        - Between 10-50 words
        - Inspirational in nature
        
        Return only the motivational quote without any additional text or quotation marks.
        """
        
        # Use the latest Chat Completions API
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can change to "gpt-4" for better results if you have access
            messages=[
                {
                    "role": "system", 
                    "content": "You are an expert motivational speaker who creates inspiring quotes."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            max_tokens=100,
            temperature=0.8,  # Higher temperature for more creative quotes
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )
        
        # Extract the generated quote
        motivational_quote = response.choices[0].message.content.strip()
        return motivational_quote
        
    except openai.AuthenticationError:
        return "❌ Invalid API key. Please check your OpenAI API key and try again."
    except openai.RateLimitError:
        return "❌ Rate limit exceeded. Please try again later."
    except openai.APIError as e:
        return f"❌ OpenAI API error: {str(e)}"
    except Exception as e:
        return f"❌ An unexpected error occurred: {str(e)}"

def main():
    # App title and description
    st.title("✨ Motivational Quote Generator")
    st.markdown("Transform any text into an inspiring motivational quote using AI!")
    
    # Sidebar for API key input
    with st.sidebar:
        st.header("🔐 Configuration")
        st.markdown("Enter your OpenAI API key to get started:")
        
        # Secure API key input
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            placeholder="sk-...",
            help="Your API key is not stored and only used for this session"
        )
        
        if api_key:
            st.success("✅ API key provided")
        else:
            st.warning("⚠️ Please enter your OpenAI API key")
        
        st.markdown("---")
        st.markdown("### 📝 How to get an API key:")
        st.markdown("1. Go to [OpenAI Platform](https://platform.openai.com/)")
        st.markdown("2. Sign up or log in")
        st.markdown("3. Navigate to API keys section")
        st.markdown("4. Create a new secret key")
        st.markdown("5. Copy and paste it above")
    
    # Main content area
    st.markdown("### 📝 Enter Your Text")
    
    # Text input area
    input_text = st.text_area(
        "What's on your mind? Share your thoughts, feelings, or situation:",
        placeholder="E.g., I'm feeling stressed about my upcoming presentation at work...",
        height=100,
        help="Enter any text describing your current situation, feelings, or thoughts"
    )
    
    # Generate quote button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        generate_button = st.button(
            "🎯 Generate Motivational Quote",
            type="primary",
            use_container_width=True
        )
    
    # Generate and display the motivational quote
    if generate_button:
        if not api_key:
            st.error("❌ Please enter your OpenAI API key in the sidebar first.")
        elif not input_text.strip():
            st.error("❌ Please enter some text to generate a motivational quote.")
        else:
            # Show loading spinner
            with st.spinner("🤖 AI is crafting your motivational quote..."):
                # Generate the quote
                quote = generate_motivational_quote(input_text.strip(), api_key)
                
                # Display the result
                if quote.startswith("❌"):
                    st.error(quote)
                else:
                    st.markdown("### 🌟 Your Motivational Quote:")
                    
                    # Display quote in a nice container
                    st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        padding: 2rem;
                        border-radius: 15px;
                        margin: 1rem 0;
                        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
                    ">
                        <h3 style="color: white; text-align: center; font-style: italic; margin: 0; line-height: 1.5;">
                            "{quote}"
                        </h3>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Add some extra features
                    st.balloons()  # Celebratory animation
                    
                    # Copy to clipboard functionality (requires user action)
                    st.markdown("---")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("📋 Copy Quote"):
                            st.code(f'"{quote}"', language=None)
                            st.success("Quote displayed above - you can now copy it!")
                    
                    with col2:
                        if st.button("🔄 Generate Another"):
                            st.experimental_rerun()
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666; font-size: 0.8em;'>"
        "Made with ❤️ using Streamlit and OpenAI | Keep going, you've got this! 💪"
        "</div>", 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()