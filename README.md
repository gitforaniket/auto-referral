# Auto Referral Tool 🚀

An AI-powered tool that analyzes resumes against job descriptions to generate accurate candidate assessments and automated referrals.

## Features ✨

- 📄 Resume parsing (PDF & DOCX support)
- 🔍 Automated job description extraction
- 🤖 AI-powered candidate-job matching
- 📊 Detailed candidate scoring
- 📝 Smart referral note generation
- 🌐 User-friendly web interface

## Prerequisites 📋

- Python 3.8 or higher
- OpenAI API key
- Greenhouse API key (for automated referrals)

## Installation 🛠️

1. Clone the repository:
```bash
git clone https://github.com/gitforaniket/auto-referral.git
cd auto-referral
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
.\venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```
Edit `.env` file and add your API keys:
```env
OPENAI_API_KEY=your_openai_api_key_here
GREENHOUSE_API_KEY=your_greenhouse_api_key_here
```

## Usage 🚀

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your browser and navigate to the displayed URL (typically `http://localhost:8501`)

3. Upload a resume (PDF/DOCX) and provide the job posting URL

4. Review the analysis and generated referral note

## Features in Detail 🔍

### Resume Parsing
- Supports PDF and DOCX formats
- Extracts text while maintaining structure
- Handles various resume layouts

### Job Description Analysis
- Automated extraction from job posting URLs
- Supports multiple job board platforms
- Intelligent parsing of requirements

### AI-Powered Matching
- LLM-based analysis of resume against job requirements
- Detailed scoring system
- Identification of key strengths and gaps

### Referral Note Generation
- AI-generated professional referral notes
- Highlights relevant experience and skills
- Customizable output format

## Future Enhancements 🔮

- [ ] Automated Greenhouse API referral submission
- [ ] Support for additional resume formats
- [ ] Job description caching
- [ ] Batch processing for multiple candidates
- [ ] Resume formatting suggestions
- [ ] Email notifications
- [ ] Scoring history database
- [ ] Enhanced matching algorithms

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## License 📄

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments 🙏

- Built with OpenAI's GPT models
- Powered by Langchain
- Built using Streamlit
