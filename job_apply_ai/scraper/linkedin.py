"""
LinkedIn Job Scraper Module

This module provides functionality to scrape job listings from LinkedIn,
using the linkedin-jobs-api Node.js package instead of Selenium for better stability.
"""

import os
import json
import subprocess
import logging
from datetime import datetime
import pandas as pd
import requests
from bs4 import BeautifulSoup

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class LinkedInScraper:
    """
    A class to scrape job listings from LinkedIn using a Node.js API wrapper.
    """
    
    def __init__(self, headless=True):
        """
        Initialize the LinkedIn scraper.
        
        Args:
            headless (bool): Kept for backward compatibility. Not used.
        """
        self.node_script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'node_linkedin.js')
        
    def scrape_job_listings(self, keyword, location, max_jobs=10, date_since="pastMonth", job_type="", remote_filter="", experience_level="", max_days_old=14):
        """
        Scrape job listings from LinkedIn based on keyword and location.
        
        Args:
            keyword (str): Job title or keyword to search for.
            location (str): Location to search in.
            max_jobs (int): Maximum number of jobs to scrape.
            date_since (str): pastMonth, pastWeek, or past24Hours.
            job_type (str): full time, part time, contract, etc.
            remote_filter (str): remote, on-site, hybrid.
            experience_level (str): entry level, associate, senior, etc.
            max_days_old (int): Maximum age of job postings in days.
            
        Returns:
            list: List of dictionaries containing job details.
        """
        logger.info(f"Scraping LinkedIn jobs for '{keyword}' in '{location}' using Node API (limit {max_jobs})")
        
        try:
            # Call the Node.js script
            result = subprocess.run(
                ['node', self.node_script_path, keyword, location, str(max_jobs), date_since, job_type, remote_filter, experience_level],
                capture_output=True,
                text=True,
                check=False
            )
            
            if result.returncode != 0:
                logger.error(f"Node script failed with output: {result.stderr}")
                return []
                
            output = result.stdout.strip()
            
            # The script might output debugging info, try to find JSON block
            if not output.startswith('['):
                try:
                    start_idx = output.find('[')
                    end_idx = output.rfind(']') + 1
                    if start_idx >= 0 and end_idx > 0:
                        output = output[start_idx:end_idx]
                except Exception:
                    pass
            
            jobs_data = json.loads(output)
            
            if 'error' in jobs_data:
                logger.error(f"Error from LinkedIn API: {jobs_data['error']}")
                return []
                
            formatted_jobs = []
            for job in jobs_data:
                formatted_jobs.append({
                    "title": job.get('position', 'Unknown Title'),
                    "company": job.get('company', 'Unknown Company'),
                    "link": job.get('jobUrl', ''),
                    "source": "LinkedIn",
                    "posted_days_ago": job.get('date', 'Unknown')
                })
                
            logger.info(f"Successfully retrieved {len(formatted_jobs)} job listings")
            return formatted_jobs
            
        except Exception as e:
            logger.error(f"Error during job scraping: {str(e)}")
            return []
    
    def fetch_job_description(self, job_url):
        """
        Fetch the full job description from a LinkedIn job URL.
        
        Args:
            job_url (str): URL of the LinkedIn job posting.
            
        Returns:
            tuple: (job_title, company_name, job_description)
        """
        logger.info(f"Fetching job description from {job_url}")
        
        try:
            # Add headers to mimic a browser request
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(job_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Job Title
            job_title = ""
            title_elem = soup.find('h1', class_='top-card-layout__title') or soup.find('h1', class_='topcard__title')
            if title_elem:
                job_title = title_elem.get_text(strip=True)
            
            # Company Name
            company_name = ""
            company_elem = soup.find('a', class_='topcard__org-name-link')
            if company_elem:
                company_name = company_elem.get_text(strip=True)
            
            # Job Description
            job_description = ""
            desc_elem = soup.find('div', class_='show-more-less-html__markup') or soup.find('div', class_='description__text')
            if desc_elem:
                job_description = desc_elem.get_text(strip=True)
            
            return job_title, company_name, job_description
            
        except Exception as e:
            logger.error(f"Error fetching job description via requests: {str(e)}")
            return "", "", ""
    
    def save_jobs_to_excel(self, jobs, filename=None):
        """
        Save scraped jobs to an Excel file.
        
        Args:
            jobs (list): List of job dictionaries.
            filename (str, optional): Output filename. If None, generates a filename with today's date.
            
        Returns:
            str: Path to the saved Excel file.
        """
        if not jobs:
            logger.warning("No jobs to save")
            return None
        
        df = pd.DataFrame(jobs)
        
        import re
        def clean_for_excel(text):
            if isinstance(text, str):
                return re.sub(r'[\000-\010]|[\013-\014]|[\016-\037]', '', text)
            return text
            
        for col in df.columns:
            df[col] = df[col].apply(clean_for_excel)
        
        if filename is None:
            today_date = datetime.today().strftime("%Y-%m-%d")
            filename = f"linkedin_jobs_{today_date}.xlsx"
        
        df.to_excel(filename, index=False)
        logger.info(f"Saved {len(jobs)} jobs to {filename}")
        
        return filename

def main():
    """
    Main function to demonstrate the LinkedIn scraper.
    """
    keyword = input("Enter job title (e.g., Software Engineer): ")
    location = input("Enter location (e.g., Remote, New York, Berlin): ")
    
    scraper = LinkedInScraper()
    jobs = scraper.scrape_job_listings(keyword, location, max_jobs=5)
    
    if jobs:
        # Fetch full job descriptions
        for i, job in enumerate(jobs):
            logger.info(f"Fetching description for job {i+1}/{len(jobs)}: {job['title']}")
            title, company, description = scraper.fetch_job_description(job['link'])
            jobs[i]['description'] = description
        
        # Save to Excel
        filename = scraper.save_jobs_to_excel(jobs)
        print(f"\n✅ Jobs saved to {filename}")
    else:
        print("\n❌ No LinkedIn jobs found.")

if __name__ == "__main__":
    main()