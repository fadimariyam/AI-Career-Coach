#AI Resume Advisor
#Importing essential packages
import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
import PyPDF2
from PIL import Image
from io import BytesIO
import base64

# Load environment variables
load_dotenv()
hf_token = os.getenv('HUGGINGFACEHUB_API_TOKEN')

# Initialize Hugging Face Inference Client
client = InferenceClient(model="mistralai/Mistral-7B-Instruct-v0.3", token=hf_token)

# Streamlit Page Config
st.set_page_config(page_title="AI Career Advisor", page_icon="📌", layout="centered")

# Sidebar Navigation
img1=Image.open('logo.png')

# Convert image to base64
buffered = BytesIO()
img1.save(buffered, format="PNG")
img_base64 = base64.b64encode(buffered.getvalue()).decode()

# Inject HTML + CSS to style the image as a circle and center it
st.sidebar.markdown(
    f"""
    <style>
    .sidebar-img {{
        display: block;
        margin-left: auto;
        margin-right: auto;
        width: 100px;
        height: 100px;
        border-radius: 50%;
        object-fit: cover;
    }}
    </style>
    <img class="sidebar-img" src="data:image/png;base64,{img_base64}">
    """,
    unsafe_allow_html=True
)

st.sidebar.title("MENU")
page = st.sidebar.radio("", ["🏠 Home", "💼 Resume Analyzer", "🎥 Refer"])

# Common CSS styling
st.markdown("""
<style>
body {
    background-color: #f9f9fb;
    font-family: 'Poppins', sans-serif;
}
h1, h2, h3 {
    color: #3b3b98;
}
footer {
    position: fixed;
    bottom: 0;
    width: 100%;
    text-align: center;
    color: #777;
    padding: 10px;
}
            .stButton>button {
            background: linear-gradient(90deg, #3949ab, #1e88e5);
            color: white;
            font-weight: bold;
            border-radius: 10px;
            padding: 0.6em 2em;
            transition: all 0.3s ease-in-out;
            border: none;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg, #1e88e5, #3949ab);
            transform: scale(1.05);
        }
        .result-card {
            background-color: #ffffff;
            border-radius: 10px;
            padding: 1.5rem;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
            margin-top: 1.5rem;
        }
</style>
""", unsafe_allow_html=True)


#HOME PAGE
if page == "🏠 Home":
    st.title("👩‍🏫 Welcome to AI Career Advisor!")
    img2=Image.open('cc.jpg')
    st.image(img2, use_container_width=True)
    st.markdown("""
    ### 📍 About Model
    Our **AI Career Advisor** uses **state-of-the-art LLMs (Large Language Models)** such as **Mistral 7B Instruct** to:
    - Analyze your resume and highlight strengths & weaknesses.  
    - Generate mock interview questions with ideal answers.  
    - Match your skills to job descriptions for better career alignment.

    This model harnesses the power of **AI/ML** to turn your **resume data into actionable insights** for your professional growth.
    """)

    st.info("💡 Tip: Head over to the **Resume Analyzer** page to upload your resume and get personalized feedback!")


#ANALYZER PAGE
elif page == "💼 Resume Analyzer":
    st.title("💼 AI Career Advisor")
    st.write("Upload your resume to get **AI-powered assistance** in improving your career profile!")
    st.markdown("<br>", unsafe_allow_html=True)    
    video_file = open('logov.mp4', 'rb')
    video_bytes = video_file.read()
    st.video(video_bytes,start_time=30)
    st.markdown("<br>", unsafe_allow_html=True)  
    # Select task
    task = st.selectbox("🎯Choose a task:", ["Resume Review", "Interview Guide", "Job Match"])
    st.markdown("<br>", unsafe_allow_html=True)  
    # Upload or text input
    uploaded_file = st.file_uploader("📃 Upload your Resume (PDF Format)", type=["pdf"])
    user_input = st.text_area("Or paste text regarding your resume summary or job description")

    def extract_text_from_pdf(pdf_file):
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text.strip()
    
    if st.button("✨ Generate Advice"):
        if not user_input and not uploaded_file:
            st.warning("⚠️ Please upload a file or enter a text.")
        else:
            resume_text = extract_text_from_pdf(uploaded_file) if uploaded_file else user_input

            # Create prompt
            if task == "Resume Review":
                prompt = f"Review this resume text and suggest improvements:\n\n{resume_text}"
            elif task == "Interview Guide":
                prompt = f"Generate five likely interview questions and ideal answers based on this resume:\n\n{resume_text}"
            else:
                prompt = f"Match this resume to suitable job descriptions:\n\n{resume_text}"

            with st.spinner("🤖 AI is analyzing your input..."):
                response = client.chat_completion(
                    model="mistralai/Mistral-7B-Instruct-v0.3",
                    messages=[
                        {"role": "system", "content": "You are an expert AI career advisor."},
                        {"role": "user", "content": prompt},
                    ],
                    max_tokens=700,
                    temperature=0.7
                )

            ai_text = response.choices[0].message["content"]
            st.success("✅ Analysis Complete!")
            st.subheader("📈 AI Suggestions")
            st.write(ai_text)


#REFER PAGE
elif page == "🎥 Refer":
    st.title("🎥 Resume & CV Creation Resources")
    st.write("Enhance your resume and interview preparation with these helpful videos and articles:")
    st.divider()
    st.video("https://www.youtube.com/watch?v=R3abknwWX7k&pp=ygUTZWxldmF0ZSB5b3VyIHJlc3VtZQ%3D%3D",start_time=30)
    st.video("https://www.youtube.com/watch?v=lFxWw_IG7Uo&pp=ygUTZWxldmF0ZSB5b3VyIHJlc3VtZQ%3D%3D",start_time=30)
    st.video("https://www.youtube.com/watch?v=a43Je1KQY3s&pp=ygUTZWxldmF0ZSB5b3VyIHJlc3VtZQ%3D%3D",start_time=30)
    st.divider()
    st.markdown("""
    ### 📘 Additional Resources:
    - [🔗 Resume Writing Tips – Coursera Guide](https://www.coursera.org/articles/ways-to-enhance-your-resume)
    - [🔗 AI Resume Optimization – Indeed Guide](https://www.indeed.com/career-advice/resumes-cover-letters/how-to-improve-resume)
    - [🔗 Modern Resume Design Templates](https://www.canva.com/p/wisscreative/collections/AYv3Dp1Oo-Ewpyjtj32DVw)
    """)


#FOOTER PAGE
st.divider()
st.markdown(
    """
    <div style="display: flex; justify-content: center; padding-top: 50px;">
        <p style="font-size: 14px; color: #555;">
            Career Advisor © Made with ❤️ using Streamlit | Powered by Hugging Face & Mistral AI
        </p>
    </div>
    """,
    unsafe_allow_html=True
)



