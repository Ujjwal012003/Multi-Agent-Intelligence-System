from openai import OpenAI
from pypdf import PdfReader
import json
import os
from dotenv import load_dotenv

load_dotenv(override=True)

class RecruitmentAgent:
    def __init__(self):
        self.openai = OpenAI()

    def extract_text_from_pdf(self, pdf_file):
        try:
            reader = PdfReader(pdf_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            return f"Error reading PDF: {e}"

    def analyze_fit(self, job_description, resume_file):
        resume_text = self.extract_text_from_pdf(resume_file)
        
        prompt = f"""
        You are an expert Technical Recruiter and Hiring Manager.
        
        Job Description:
        {job_description}
        
        Candidate Resume:
        {resume_text}
        
        Task:
        Analyze the candidate's fit for this role.
        
        Output Format:
        Provide the response in JSON format with the following keys:
        - "match_score": A number between 0 and 100 representing the fit.
        - "strengths": A list of 3-5 key strengths relevant to the JD.
        - "weaknesses": A list of 3-5 missing skills or areas of concern.
        - "recommendation": A brief summary (2-3 sentences) on whether to interview this candidate.
        """
        
        try:
            response = self.openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful hiring assistant. Always respond in valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {
                "match_score": 0,
                "strengths": [],
                "weaknesses": [f"Error analyzing fit: {e}"],
                "recommendation": "Analysis failed."
            }
