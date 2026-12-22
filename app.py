import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# --------------------------------
# LOAD API KEY
# --------------------------------

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="CodeDoctor AI",
    page_icon="💻",
    layout="wide"
)

# --------------------------------
# WHITE THEME CSS
# --------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

/* All Text Black */
.stApp p,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp label,
.stApp span,
.stApp li,
.stMarkdown {
    color: #000000;
}

/* Header */
.main-title {
    text-align: center;
    font-size: 45px;
    font-weight: 800;
    color: #000000 !important;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #333333 !important;
    margin-bottom: 25px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #ffffff !important;
    border-right: 1px solid #dddddd;
}

[data-testid="stSidebar"] * {
    color: #000000 !important;
}

/* Chat Input Box */
[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 2px solid #2563eb !important;
    border-radius: 12px !important;
}

/* Typed Chat Text */
[data-testid="stChatInput"] textarea {
    background-color: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    font-size: 16px !important;
}

/* Chat Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background-color: #ffffff !important;
    border: 1px solid #dddddd !important;
    border-radius: 12px !important;
    padding: 15px;
}

/* User and AI Answers */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] span {
    color: #000000 !important;
}

/* Text Area */
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border: 1px solid #999999 !important;
    border-radius: 10px !important;
    font-size: 15px !important;
}

/* Text Area Placeholder */
.stTextArea textarea::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
}

/* Select Box */
.stSelectbox div[data-baseweb="select"] {
    background-color: #ffffff !important;
    color: #000000 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* Dropdown Options */
[data-baseweb="popover"] {
    background-color: #ffffff !important;
}

[data-baseweb="menu"] {
    background-color: #ffffff !important;
}

[data-baseweb="menu"] * {
    color: #000000 !important;
}

/* Buttons */
.stButton button {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 20px !important;
    font-weight: bold !important;
}

.stButton button p {
    color: #ffffff !important;
}

.stButton button:hover {
    background-color: #1d4ed8 !important;
}

/* Code Blocks */
.stCodeBlock {
    background-color: #f1f5f9 !important;
    border: 1px solid #dddddd !important;
    border-radius: 10px !important;
}

.stCodeBlock pre,
.stCodeBlock code {
    color: #000000 !important;
}

/* Chat Code */
[data-testid="stChatMessage"] pre {
    background-color: #f1f5f9 !important;
}

[data-testid="stChatMessage"] code {
    color: #000000 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #333333 !important;
    padding: 20px;
    font-size: 14px;
}

/* Divider */
hr {
    border-color: #dddddd !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# API CONNECTION
# --------------------------------

if not API_KEY:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

try:
    client = Groq(api_key=API_KEY)

except Exception as e:
    st.error(f"API Connection Error: {e}")
    st.stop()


# --------------------------------
# SESSION STATE
# --------------------------------

if "history" not in st.session_state:
    st.session_state.history = []


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="main-title">💻 CodeDoctor AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Intelligent AI Programming Assistant</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🩺 CodeDoctor AI")

st.sidebar.markdown("### Select Your Tool")

mode = st.sidebar.selectbox(
    "Choose a Feature",
    [
        "AI Chat",
        "Bug Detector",
        "Auto Code Fixer",
        "Code Explainer",
        "Code Optimizer",
        "Code Generator",
        "Code Converter"
    ]
)

language = st.sidebar.selectbox(
    "Programming Language",
    [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS"
    ]
)

st.sidebar.divider()

if st.sidebar.button("🗑️ Clear Chat History"):
    st.session_state.history = []
    st.rerun()

st.sidebar.markdown("""
### About CodeDoctor

Your personal AI programming assistant.

💻 Debug Code

🔧 Fix Errors

📖 Explain Programs

⚡ Optimize Code

🚀 Generate Programs
""")


# --------------------------------
# SYSTEM PROMPT
# --------------------------------

system_prompt = """
You are CodeDoctor AI, an expert programming assistant.

Your responsibilities:

1. Detect programming errors.
2. Fix incorrect code.
3. Explain code line by line.
4. Optimize programming code.
5. Generate complete programs.
6. Convert code between languages.
7. Help beginners understand programming.

Instructions:

- Always respond in simple English.
- Use clear headings.
- Display code in proper code blocks.
- Explain errors and corrections.
- Provide complete corrected code.
- Give examples whenever useful.
- Be friendly and professional.
"""


# --------------------------------
# MAIN APPLICATION
# --------------------------------

st.subheader("🛠️ " + mode)


# --------------------------------
# AI CHAT
# --------------------------------

if mode == "AI Chat":

    # Display Chat History

    for msg in st.session_state.history:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat Input

    user_input = st.chat_input(
        "Type your programming question here..."
    )

    if user_input:

        st.session_state.history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

        messages.extend(st.session_state.history[-12:])

        try:

            with st.chat_message("assistant"):

                with st.spinner("CodeDoctor is thinking..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=messages,
                        temperature=0.5
                    )

                    answer = response.choices[0].message.content

                st.markdown(answer)

            st.session_state.history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:

            st.error(f"AI Error: {e}")


# --------------------------------
# OTHER CODING TOOLS
# --------------------------------

else:

    if mode == "Code Generator":

        user_input = st.text_area(
            "Describe the program you want:",
            height=180,
            placeholder="Example: Create a Python calculator..."
        )

    else:

        user_input = st.text_area(
            "Paste your programming code:",
            height=250,
            placeholder="Enter your programming code here..."
        )


    # --------------------------------
    # ANALYSIS BUTTON
    # --------------------------------

    if st.button("🚀 Analyze with CodeDoctor"):

        if not user_input.strip():

            st.warning("Please enter your code or description.")

        else:

            if mode == "Bug Detector":

                instruction = (
                    f"Find errors in this {language} code. "
                    "Explain errors and suggest corrections."
                )

            elif mode == "Auto Code Fixer":

                instruction = (
                    f"Fix this {language} code. "
                    "Provide complete corrected code and explain changes."
                )

            elif mode == "Code Explainer":

                instruction = (
                    f"Explain this {language} code line by line "
                    "using simple English."
                )

            elif mode == "Code Optimizer":

                instruction = (
                    f"Optimize this {language} code. "
                    "Improve readability and efficiency."
                )

            elif mode == "Code Generator":

                instruction = (
                    f"Generate a complete {language} program "
                    "based on the given requirement."
                )

            elif mode == "Code Converter":

                instruction = (
                    f"Convert the provided code into {language}. "
                    "Explain the conversion."
                )

            prompt = f"""
            {instruction}

            User Input:

            {user_input}
            """

            try:

                with st.spinner("🔍 CodeDoctor is analyzing..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
                                "role": "system",
                                "content": system_prompt
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.4
                    )

                    answer = response.choices[0].message.content

                st.success("✅ Analysis Completed!")

                st.subheader("🩺 CodeDoctor Report")

                st.markdown(answer)

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.markdown("""
<div class="footer">
    💻 CodeDoctor AI
    <br>
    Powered by Python | Streamlit | Groq AI
    <br><br>
    Your Smart Programming Partner 🚀
</div>
""", unsafe_allow_html=True)

