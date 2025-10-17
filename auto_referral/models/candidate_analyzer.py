from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from typing import Dict, Tuple

class CandidateAnalyzer:
    def __init__(self, api_key: str):
        self.llm = ChatOpenAI(temperature=0.3, api_key=api_key)

    def analyze_match(self, resume_text: str, job_description: str) -> Tuple[float, Dict[str, str]]:
        """
        Analyze the match between a resume and job description using LLM.
        Returns a tuple of (score, detailed_analysis)
        """
        prompt = ChatPromptTemplate.from_template("""
        You are an expert recruiter. Analyze the following resume against the job description.
        
        Job Description:
        {job_description}
        
        Resume:
        {resume_text}
        
        Provide a detailed analysis in the following format:
        1. Overall match score (0-100)
        2. Key strengths
        3. Missing skills or experience
        4. Additional relevant experience
        5. Final recommendation
        """)
        
        messages = prompt.format_messages(
            job_description=job_description,
            resume_text=resume_text
        )
        
        response = self.llm(messages)
        
        # Parse the response and extract score
        # This is a simplified version - you might want to add more structured parsing
        analysis_lines = response.content.split('\n')
        score = float(analysis_lines[0].split(':')[1].strip().replace('%', ''))
        
        detailed_analysis = {
            'raw_response': response.content,
            'score': score,
            'analysis': '\n'.join(analysis_lines[1:])
        }
        
        return score, detailed_analysis

    def generate_referral_note(self, analysis: Dict[str, str], score: float) -> str:
        """
        Generate a referral note based on the analysis and score.
        """
        prompt = ChatPromptTemplate.from_template("""
        Based on the following analysis and score, generate a professional referral note:
        
        Score: {score}
        Analysis: {analysis}
        
        Write a compelling referral note that highlights:
        1. Why the candidate is a strong match
        2. Their relevant experience and skills
        3. Their potential impact on the team
        
        Keep it professional, specific, and persuasive.
        """)
        
        messages = prompt.format_messages(
            score=score,
            analysis=analysis
        )
        
        response = self.llm(messages)
        return response.content