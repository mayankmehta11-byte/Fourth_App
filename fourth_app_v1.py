import streamlit as st
import openai
from openai import OpenAI
import time

# Set page configuration
st.set_page_config(
    page_title="Quote Generator - Good, Bad, and Ugly",
    page_icon="✨",
    layout="centered"
)

def generate_quote(input_text, api_key, quote_type="motivational"):
    """
    Generate a motivational or demotivational quote based on the input text using OpenAI's latest API
    """
    try:
        # Initialize OpenAI client with the provided API key
        client = OpenAI(api_key=api_key)
        
        if quote_type == "motivational":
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
            system_message = "You are an expert motivational speaker who creates inspiring quotes."
            
        else:  # demotivational
            # Create the prompt for generating demotivational quote
            prompt = f"""
            Based on the following text: "{input_text}"
            
            Create a humorous demotivational quote that relates to the theme, emotion, or situation described in the text. 
            The quote should be:
            - Darkly humorous but not cruel or offensive
            - Sarcastically realistic
            - Relevant to the input text
            - Between 10-50 words
            - In the style of classic demotivational posters
            - Funny rather than genuinely discouraging
            
            Return only the demotivational quote without any additional text or quotation marks.
            """
            system_message = "You are a witty writer who creates humorous demotivational quotes in the style of classic demotivational posters. Keep it funny, not genuinely harmful."
        
        # Use the latest Chat Completions API
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can change to "gpt-4" for better results if you have access
            messages=[
                {
                    "role": "system", 
                    "content": system_message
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
        generated_quote = response.choices[0].message.content.strip()
        return generated_quote
        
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
    st.title("✨ Quote Generator - Good, Bad, and Ugly")
    st.markdown("Transform any text into an inspiring motivational quote or a humorous demotivational quote using AI!")
    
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
    
    # Quote type selection using radio buttons (multiple choice format)
    st.markdown("### 🎯 Choose Your Quote Style")
    quote_type = st.radio(
        "Select the type of quote you want to generate:",
        ("✨ Motivational Quote", "😏 Demotivational Quote"),
        index=0,  # Default to motivational
        help="Choose between inspiring motivational quotes or humorous demotivational quotes"
    )
    
    # Convert display text to simple string for processing
    selected_type = "motivational" if "Motivational" in quote_type else "demotivational"
    
    # Conditional dropdown based on selection
    quote_style = None
    
    if selected_type == "motivational":
        st.markdown("### 🌟 Choose Motivational Style")
        quote_style = st.selectbox(
            "Select the style of motivational quote:",
            (
                "💪 Action-Oriented (Focus on taking action and perseverance)",
                "🧠 Wisdom-Based (Philosophical and thoughtful insights)",
                "❤️ Emotional Support (Comforting and encouraging)",
                "🚀 Achievement-Focused (Success and goal-oriented)"
            ),
            help="Different styles of motivational quotes to match your mood"
        )
    
    elif selected_type == "demotivational":
        st.markdown("### 😏 Choose Demotivational Style")
        quote_style = st.selectbox(
            "Select the style of demotivational quote:",
            (
                "🤷 Workplace Humor (Office life and corporate struggles)",
                "📚 Life Lessons (Sarcastically realistic life advice)",
                "🎯 Expectation vs Reality (When things don't go as planned)",
                "🤖 Modern Problems (Technology and contemporary life issues)"
            ),
            help="Different styles of humorous demotivational quotes"
        )
    
    # Show current selections (for debugging - you can remove this later)
    if quote_style:
        st.info(f"Selected: {quote_type} → {quote_style.split(' (')[0]}")
    
    # Generate quote button
    st.markdown("### 🚀 Generate Your Quote")
    generate_button = st.button(
        "🎯 Generate Quote",
        type="primary",
        use_container_width=True,
        help=f"Click to generate your {selected_type} quote"
    )
    
    # Generate and display the quote
    if generate_button:
        if not api_key:
            st.error("❌ Please enter your OpenAI API key in the sidebar first.")
        elif not input_text.strip():
            st.error("❌ Please enter some text to generate a quote.")
        else:
            # Show loading spinner
            loading_message = f"🤖 AI is crafting your {selected_type} quote..."
            with st.spinner(loading_message):
                # Generate the quote
                quote = generate_quote(input_text.strip(), api_key, selected_type)
                
                # Display the result
                if quote.startswith("❌"):
                    st.error(quote)
                else:
                    # Different styling for different quote types
                    if selected_type == "motivational":
                        st.markdown("### 🌟 Your Motivational Quote:")
                        gradient_colors = "background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"
                        st.balloons()  # Celebratory animation for motivational quotes
                    else:
                        st.markdown("### 😏 Your Demotivational Quote:")
                        gradient_colors = "background: linear-gradient(135deg, #434343 0%, #000000 100%);"
                        st.snow()  # Snow animation for demotivational quotes
                    
                    # Display quote in a nice container
                    st.markdown(f"""
                    <div style="
                        {gradient_colors}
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
        "Made with ❤️ using Streamlit and OpenAI | Choose your vibe: Motivational ✨ or Demotivational 😏"
        "</div>", 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()