import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# Import Agents
from agents.financial_crew.crew import FinancialCrew
from agents.debate_crew.crew import DebateCrew
from agents.digital_twin.twin import DigitalTwin
from agents.recruitment_agent.recruiter import RecruitmentAgent

st.set_page_config(page_title="Central Intelligence", page_icon="🧠", layout="wide")

st.title("🧠 Central Intelligence System")

# Sidebar Navigation
mode = st.sidebar.radio("Select Agent", ["Home", "Financial Analyst", "Debate Arena", "Digital Twin", "Recruitment Agent"])

if mode == "Home":
    st.markdown("""
    ### Welcome to your Multi-Agent Operating System.
    
    Select an agent from the sidebar to begin:
    
    *   **📊 Financial Analyst**: Deep dive research and analysis on any company.
    *   **⚖️ Debate Arena**: Watch AI debate complex topics and render a verdict.
    *   **👤 Digital Twin**: Upload your resume and chat with your own digital representative.
    *   **🎯 Recruitment Agent**: Analyze resumes against job descriptions to find the perfect fit.
    """)

elif mode == "Financial Analyst":
    st.header("📊 Financial Analyst")
    company = st.text_input("Enter Company Name (e.g., Tesla, Apple)")
    
    if st.button("Generate Report"):
        if company:
            with st.spinner(f"Researching {company}... This may take a minute."):
                try:
                    crew = FinancialCrew()
                    result = crew.run(company)
                    st.markdown(result)
                except Exception as e:
                    st.error(f"An error occurred: {e}")
        else:
            st.warning("Please enter a company name.")

elif mode == "Debate Arena":
    st.header("⚖️ Debate Arena")
    topic = st.text_input("Enter Debate Topic (e.g., UBI, AI Safety)")
    
    if st.button("Start Debate"):
        if topic:
            with st.spinner(f"Debating '{topic}'..."):
                try:
                    crew = DebateCrew()
                    result = crew.run(topic)
                    st.markdown(result)
                except Exception as e:
                    st.error(f"An error occurred: {e}")
        else:
            st.warning("Please enter a topic.")

elif mode == "Digital Twin":
    st.header("👤 Digital Twin")

    # Setup Section
    with st.expander("⚙️ Configure Twin", expanded="twin" not in st.session_state):
        st.write("Upload your details to create your own Digital Twin.")
        user_name = st.text_input("Your Name", value="Ujjwal Bhardwaj")
        uploaded_pdf = st.file_uploader("Upload Resume (PDF)", type="pdf")
        user_bio = st.text_area("Bio / Summary", height=150, placeholder="Paste your professional summary here...")
        
        if st.button("Create Twin"):
            if user_name and (uploaded_pdf or user_bio):
                with st.spinner("Initializing Digital Twin..."):
                    try:
                        # Create twin instance
                        twin_instance = DigitalTwin(
                            name=user_name,
                            pdf_file=uploaded_pdf,
                            summary_text=user_bio
                        )
                        st.session_state.twin = twin_instance
                        st.success(f"Digital Twin for {user_name} is ready!")
                        # Clear chat history on new twin creation
                        st.session_state.messages = []
                    except Exception as e:
                        st.error(f"Error creating twin: {e}")
            else:
                st.warning("Please provide at least a Name and either a Resume or Bio.")

    # Chat Interface
    if "twin" in st.session_state:
        st.subheader(f"Chat with {st.session_state.twin.name}")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display chat messages from history on app rerun
        for message in st.session_state.messages:
            if message["role"] != "system":
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

        # React to user input
        if prompt := st.chat_input("Ask me anything..."):
            # Display user message in chat message container
            st.chat_message("user").markdown(prompt)
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})

            with st.spinner("Thinking..."):
                try:
                    # Use the active twin instance
                    response = st.session_state.twin.get_response(st.session_state.messages)
                    
                    # Display assistant response in chat message container
                    with st.chat_message("assistant"):
                        st.markdown(response)
                    
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"Error: {e}")
    else:
        st.info("Please configure and create your Digital Twin above to start chatting.")

elif mode == "Recruitment Agent":
    st.header("🎯 Recruitment Agent")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Job Description")
        jd = st.text_area("Paste the Job Description here", height=300)
        
    with col2:
        st.subheader("Candidate Resume")
        resume_pdf = st.file_uploader("Upload Resume (PDF)", type="pdf", key="recruiter_resume")
        
    if st.button("Analyze Fit"):
        if jd and resume_pdf:
            with st.spinner("Analyzing candidate fit..."):
                try:
                    recruiter = RecruitmentAgent()
                    result = recruiter.analyze_fit(jd, resume_pdf)
                    
                    # Display Results
                    st.divider()
                    
                    # Score
                    score = result.get("match_score", 0)
                    if score >= 80:
                        st.success(f"### Match Score: {score}% 🚀")
                    elif score >= 50:
                        st.warning(f"### Match Score: {score}% ⚠️")
                    else:
                        st.error(f"### Match Score: {score}% ❌")
                        
                    # Recommendation
                    st.info(f"**Recommendation:** {result.get('recommendation', 'No recommendation provided.')}")
                    
                    # Pros & Cons
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown("#### ✅ Strengths")
                        for strength in result.get("strengths", []):
                            st.write(f"- {strength}")
                            
                    with c2:
                        st.markdown("#### 🚩 Weaknesses")
                        for weakness in result.get("weaknesses", []):
                            st.write(f"- {weakness}")
                            
                except Exception as e:
                    st.error(f"An error occurred: {e}")
        else:
            st.warning("Please provide both a Job Description and a Resume.")
