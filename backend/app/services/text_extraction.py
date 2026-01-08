import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict
import re


def extract_from_url(url: str) -> Optional[Dict[str, str]]:
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        title = ""
        if soup.find('title'):
            title = soup.find('title').get_text().strip()
        elif soup.find('h1'):
            title = soup.find('h1').get_text().strip()
        
        article_text = ""
        article_tags = soup.find_all(['article', 'main', 'div'], class_=re.compile(r'(article|content|post|story)'))
        
        if article_tags:
            for tag in article_tags:
                article_text += tag.get_text(separator=' ', strip=True) + " "
        else:
            paragraphs = soup.find_all('p')
            article_text = ' '.join([p.get_text(strip=True) for p in paragraphs])
        
        article_text = re.sub(r'\s+', ' ', article_text).strip()
        
        return {
            "title": title,
            "text": article_text,
            "url": url
        }
    except Exception as e:
        raise ValueError(f"Failed to extract content from URL: {str(e)}")


def extract_from_file(file_content: bytes, filename: str) -> str:
    try:
        text = file_content.decode('utf-8')
        return text.strip()
    except UnicodeDecodeError:
        try:
            text = file_content.decode('latin-1')
            return text.strip()
        except Exception as e:
            raise ValueError(f"Failed to decode file: {str(e)}")
