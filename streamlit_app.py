import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import os
import json

# -----------------------
# Load Environment
# -----------------------
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_api_key)

# -----------------------
# Page Config
# -----------------------
st.set_page_config(
    page_title="AI CopyCraft Studio",
    page_icon="✨",
    layout="wide"
)

# -----------------------
# Session State
# -----------------------
if "history" not in st.session_state:
    try:
        with open("history.json", "r") as file:
            st.session_state.history = json.load(file)
    except:
        st.session_state.history = []

if "selected_copy" not in st.session_state:
    st.session_state.selected_copy = None

# -----------------------
# Sidebar
# -----------------------
theme = st.sidebar.selectbox(
    "🎨 Choose Theme",
    ["Light Mode", "Dark Mode"]
)

if theme == "Dark Mode":
    bg_color = "#0E1117"
    text_color = "white"
    card_color = "#262730"
else:
    bg_color = "#F8F9FA"
    text_color = "#000000"
    card_color = "#FFFFFF"

st.sidebar.markdown("## 🕒 History")

if len(st.session_state.history) == 0:
    st.sidebar.info("No history yet.")

else:
    for i, item in enumerate(reversed(st.session_state.history)):

        if st.sidebar.button(
            f"📌 {item['product']} ({item['content_type']})",
            key=f"history_{i}"
        ):
            st.session_state.selected_copy = item["copy"]

if st.sidebar.button("🗑 Clear History"):
    st.session_state.history = []
    st.session_state.selected_copy = None
    st.rerun()
st.sidebar.markdown("---")

st.sidebar.subheader("ℹ️ About This Tool")

st.sidebar.write("""
AI CopyCraft Studio is an AI-powered marketing copy generator.

✨ It helps users create:

• LinkedIn Posts

• Instagram Captions

• Facebook Ad Copy

• Email Marketing

• Product Descriptions

Powered by Groq AI 🤖
""")
# -----------------------
# Premium CSS
# -----------------------
st.markdown(f"""
<style>

.stApp {{
    background-color:{bg_color};
    color:{text_color};
}}

h1,h2,h3,p,label{{
    color:{text_color};
}}

.stTextInput,
.stTextArea,
.stSelectbox{{
    border-radius:12px;
}}

.stButton>button{{
    width:100%;
    height:45px;
    border-radius:12px;
    font-size:18px;
}}

</style>
""", unsafe_allow_html=True)

# -----------------------
# Heading
# -----------------------
st.markdown("""
<h1 style="
text-align:center;
background:linear-gradient(90deg,#667eea,#764ba2);
-webkit-background-clip:text;
color:transparent;
font-size:55px;">
✨ AI CopyCraft Studio
</h1>

<p style="text-align:center;font-size:20px;">
Generate high-quality marketing content with AI 🚀
</p>
""", unsafe_allow_html=True)

st.divider()

# -----------------------
# Two Columns
# -----------------------
left_col, right_col = st.columns(2)
# -----------------------
# LEFT COLUMN
# -----------------------
with left_col:

    st.header("📝 Product Information")

    product_name = st.text_input(
        "Product Name"
    )

    product_description = st.text_area(
        "Product Description",
        height=150
    )

    platform = st.selectbox(
        "Platform",
        [
            "LinkedIn",
            "Instagram",
            "Facebook",
            "Email"
        ]
    )

    content_type = st.selectbox(
        "Content Type",
        [
            "LinkedIn Post",
            "Instagram Caption",
            "Facebook Ad Copy",
            "Email Marketing",
            "Product Description"
        ]
    )

    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Friendly",
            "Casual",
            "Persuasive"
        ]
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )

    top_p = st.slider(
        "Top P",
        min_value=0.0,
        max_value=1.0,
        value=0.9,
        step=0.1
    )

    generate = st.button(
        "🚀 Generate Copy",
        use_container_width=True
    )
    # -----------------------
# RIGHT COLUMN
# -----------------------
with right_col:

    st.header("🤖 Generated Content")

    # Show previous history copy
    if st.session_state.selected_copy is not None:

        st.markdown("### 📜 Previous Copy")

        st.text_area(
            "History Copy",
            st.session_state.selected_copy,
            height=220,
            disabled=True
        )

    if generate:

        prompt = f"""
You are a professional AI Copywriter.

Create a high-quality marketing copy.

Product Name:
{product_name}

Product Description:
{product_description}

Platform:
{platform}

Content Type:
{content_type}

Tone:
{tone}

Write an engaging marketing copy.

The output should include:

• Catchy Heading
• Professional Marketing Copy
• Strong Call To Action
• Relevant Hashtags
"""

        with st.spinner("Generating AI Copy..."):

            try:

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=temperature,
                    top_p=top_p
                )

                ai_response = response.choices[0].message.content

                # Save history
                st.success("✅ Copy Generated Successfully!")
# Save history
                st.session_state.history.append(
                    {
                        "product": product_name,
                        "platform": platform,
                        "content_type": content_type,
                        "copy": ai_response
                    }
                )

                with open("history.json", "w") as file:
                    json.dump(
                        st.session_state.history,
                        file,
                        indent=4
                    )
                st.text_area(
                    "Generated Copy",
                    ai_response,
                    height=320
                )

                st.download_button(
                    label="📄 Download Copy as TXT",
                    data=ai_response,
                    file_name=f"{product_name}.txt",
                    mime="text/plain"
                )

                word_count = len(ai_response.split())
                char_count = len(ai_response)

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("📝 Words", word_count)

                with col2:
                    st.metric("🔤 Characters", char_count)

            except Exception as e:

                st.error(f"❌ Error: {e}")

    else:

        st.info("👈 Fill all fields and click 'Generate Copy'.")
        # -----------------------
# -----------------------
# Information Section
# -----------------------

st.divider()

with st.expander("📖 About AI CopyCraft Studio"):

    st.write("""
AI CopyCraft Studio is an AI-powered marketing content generator.

It helps students, freelancers, business owners, and digital marketers create professional marketing content in seconds.

The tool uses Groq API to generate engaging and platform-specific marketing copy.
""")

with st.expander("🚀 How to Use"):

    st.markdown("""
1. Enter the Product Name.
2. Write a Product Description.
3. Select the Platform.
4. Choose the Content Type.
5. Select the Tone.
6. Adjust Temperature and Top P (optional).
7. Click **Generate Copy**.
8. Download the generated copy as a TXT file.
9. View previous copies from the History panel.
""")

with st.expander("⭐ Key Features"):

    st.markdown("""
✅ AI-powered content generation

✅ Multiple Content Types

✅ LinkedIn, Instagram, Facebook & Email support

✅ Professional Marketing Copy

✅ Download as TXT

✅ History Tracking

✅ Light & Dark Theme

✅ Fast AI Response
""")

with st.expander("❓ Frequently Asked Questions (FAQ)"):

    st.markdown("""
### Who can use this tool?
Students, freelancers, business owners, digital marketers, and content creators.

### Is this tool free?
Yes, it uses the Groq API. It is free within your available API usage limits.

### Can I download my generated copy?
Yes. Click **Download Copy as TXT**.

### Does this tool save my history?
Yes. Generated copies appear in the History section during the current session.

### Which platforms are supported?
LinkedIn, Instagram, Facebook, and Email Marketing.

### Can I generate different writing styles?
Yes. You can choose Professional, Friendly, Casual, or Persuasive tones.
""")
# EXTRA FEATURES
# -----------------------

st.divider()

st.markdown(
    """
    <center>

    ### 🚀 AI CopyCraft Studio

    Built with ❤️ using

    • Streamlit

    • Groq API

    • Python

    </center>
    """,
    unsafe_allow_html=True
)

# Sidebar Info
st.sidebar.markdown("---")
st.sidebar.success("✅ AI CopyCraft Studio Ready")

st.sidebar.caption("Version 1.0")

st.sidebar.markdown(
"""
Made by Amna Bibi ❤️
"""
)
