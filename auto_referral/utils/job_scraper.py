import requests
from bs4 import BeautifulSoup
from typing import Dict, Optional

class JobScraper:
    @staticmethod
    def extract_job_description(url: str) -> Optional[str]:
        """
        Extract job description from various job posting websites.
        Currently supports LinkedIn, Greenhouse, and general websites.
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Try different common job description selectors
            selectors = [
                'div.job-description',
                'div.description__text',
                'div#job-description',
                'div.description',
            ]
            
            for selector in selectors:
                element = soup.select_one(selector)
                if element:
                    return element.get_text(strip=True)
            
            # If no specific selector works, try to find the largest text block
            paragraphs = soup.find_all('p')
            if paragraphs:
                return ' '.join(p.get_text(strip=True) for p in paragraphs)
                
            return None
            
        except Exception as e:
            print(f"Error extracting job description: {str(e)}")
            return None