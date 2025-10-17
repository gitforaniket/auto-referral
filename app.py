import streamlit as st
from auto_referral.utils.resume_parser import ResumeParser
from auto_referral.utils.job_scraper import JobScraper
from auto_referral.models.candidate_analyzer import CandidateAnalyzer
import os
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    st.title("Auto Referral Analysis Tool")
    
    # Initialize the candidate analyzer with OpenAI API key
    analyzer = CandidateAnalyzer(api_key=os.getenv('OPENAI_API_KEY'))
    
    # File upload for resume
    uploaded_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=['pdf', 'docx'])
    
    # Job URL input
    job_url = st.text_input("Enter Job Posting URL")
    
    if uploaded_file and job_url:
        # Get the file extension from the uploaded file
        file_extension = uploaded_file.name.split('.')[-1].lower()
        temp_file_path = f"temp_resume.{file_extension}"
        
        st.write(f"File name: {uploaded_file.name}")
        st.write(f"File type: {uploaded_file.type}")
        st.write(f"Detected extension: {file_extension}")
        
        # Save the uploaded file temporarily with the correct extension
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        try:
            st.write(f"Attempting to parse file: {temp_file_path}")
            # Parse resume
            resume_text = ResumeParser.parse_resume(temp_file_path)
            
            # Extract job description
            job_description = JobScraper.extract_job_description(job_url)
            
            if job_description:
                # Analyze the match
                score, analysis = analyzer.analyze_match(resume_text, job_description)
                
                # Display results
                st.subheader("Analysis Results")
                st.metric("Match Score", f"{score}%")
                
                st.write(analysis['analysis'])
                
                # Generate referral note if user wants
                if st.button("Generate Referral Note"):
                    referral_note = analyzer.generate_referral_note(analysis['analysis'], score)
                    st.subheader("Referral Note")
                    st.write(referral_note)
                    
                    # Option to copy to clipboard
                    st.button("Copy to Clipboard", 
                             on_click=lambda: st.write(st.clipboard(referral_note)))
            else:
                st.error("Could not extract job description from the provided URL")
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
        
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)

if __name__ == "__main__":
    main()