import re
from typing import Dict, List, Optional
import requests
from app.core.config import settings


FAKE_NEWS_PATTERNS = [
    r'\b(BREAKING|URGENT|SHOCKING|UNBELIEVABLE|LEAKED|EXPOSED)\b',
    r'!!!+',
    r'\bALL CAPS\b.*\bALL CAPS\b',
    r'\b(click here|click now|must see|won\'t believe)\b',
]

SUSPICIOUS_DOMAINS = [
    'fake-news-site.com',
    'hoax',
    'conspiracy',
    'clickbait',
]


class MLService:
    def __init__(self):
        self.hf_token = settings.HF_API_TOKEN
        self.headers = {}
        if self.hf_token:
            self.headers = {"Authorization": f"Bearer {self.hf_token}"}
    
    def analyze_text(self, text: str, title: Optional[str] = None) -> Dict:
        combined_text = f"{title}. {text}" if title else text
        
        fake_detection = self._detect_fake_news(combined_text)
        summary = self._summarize_text(text)
        entities = self._extract_entities(text)
        sentiment = self._analyze_sentiment(text)
        explanation = self._generate_explanation(combined_text, fake_detection['score'])
        
        return {
            "label": fake_detection['label'],
            "confidence_score": fake_detection['score'],
            "summary": summary,
            "explanation": explanation,
            "entities": entities,
            "sentiment": sentiment
        }
    
    def _detect_fake_news(self, text: str) -> Dict[str, any]:
        try:
            api_url = "https://api-inference.huggingface.co/models/hamzab/roberta-fake-news-classification"
            
            payload = {"inputs": text[:512]}
            response = requests.post(api_url, headers=self.headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                results = response.json()
                
                if isinstance(results, list) and len(results) > 0:
                    predictions = results[0]
                    
                    fake_score = 0
                    real_score = 0
                    
                    for pred in predictions:
                        label = pred['label'].lower()
                        score = pred['score']
                        
                        if 'fake' in label or 'false' in label:
                            fake_score = max(fake_score, score)
                        elif 'real' in label or 'true' in label:
                            real_score = max(real_score, score)
                    
                    is_fake = fake_score > real_score
                    confidence = fake_score if is_fake else real_score
                    
                    heuristic_score = self._apply_heuristics(text)
                    
                    final_confidence = (confidence * 0.7) + (heuristic_score * 0.3)
                    
                    return {
                        "label": "fake" if is_fake else "real",
                        "score": round(final_confidence * 100, 2)
                    }
            
            return self._fallback_detection(text)
            
        except Exception as e:
            print(f"HF API Error: {e}")
            return self._fallback_detection(text)
    
    def _fallback_detection(self, text: str) -> Dict[str, any]:
        score = self._apply_heuristics(text)
        is_fake = score > 0.5
        
        return {
            "label": "fake" if is_fake else "real",
            "score": round(score * 100, 2)
        }
    
    def _apply_heuristics(self, text: str) -> float:
        score = 0.3
        
        for pattern in FAKE_NEWS_PATTERNS:
            if re.search(pattern, text, re.IGNORECASE):
                score += 0.15
        
        caps_ratio = sum(1 for c in text if c.isupper()) / (len(text) + 1)
        if caps_ratio > 0.3:
            score += 0.1
        
        exclamation_count = text.count('!')
        if exclamation_count > 3:
            score += min(0.1, exclamation_count * 0.02)
        
        return min(score, 1.0)
    
    def _summarize_text(self, text: str) -> str:
        try:
            api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
            
            max_input = 1024
            input_text = text[:max_input]
            
            payload = {
                "inputs": input_text,
                "parameters": {
                    "max_length": 80,
                    "min_length": 40,
                    "do_sample": False
                }
            }
            
            response = requests.post(api_url, headers=self.headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get('summary_text', self._extract_first_sentences(text, 2))
            
            return self._extract_first_sentences(text, 2)
            
        except Exception as e:
            print(f"Summarization error: {e}")
            return self._extract_first_sentences(text, 2)
    
    def _extract_first_sentences(self, text: str, num_sentences: int = 2) -> str:
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return '. '.join(sentences[:num_sentences]) + '.'
    
    def _extract_entities(self, text: str) -> List[Dict[str, str]]:
        try:
            api_url = "https://api-inference.huggingface.co/models/dslim/bert-base-NER"
            
            payload = {"inputs": text[:512]}
            response = requests.post(api_url, headers=self.headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                results = response.json()
                
                entities = []
                current_entity = {"word": "", "type": "", "score": 0}
                
                for item in results:
                    entity_type = item['entity_group'] if 'entity_group' in item else item.get('entity', '')
                    word = item['word'].replace('##', '')
                    score = item.get('score', 0)
                    
                    if entity_type.startswith('B-') or not current_entity['word']:
                        if current_entity['word']:
                            entities.append(current_entity)
                        current_entity = {
                            "word": word,
                            "type": entity_type.replace('B-', '').replace('I-', ''),
                            "score": score
                        }
                    else:
                        current_entity['word'] += word
                        current_entity['score'] = max(current_entity['score'], score)
                
                if current_entity['word']:
                    entities.append(current_entity)
                
                return entities[:10]
            
            return self._simple_entity_extraction(text)
            
        except Exception as e:
            print(f"Entity extraction error: {e}")
            return self._simple_entity_extraction(text)
    
    def _simple_entity_extraction(self, text: str) -> List[Dict[str, str]]:
        entities = []
        
        capitalized_words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        
        for word in set(capitalized_words[:10]):
            entities.append({
                "word": word,
                "type": "MISC",
                "score": 0.8
            })
        
        return entities
    
    def _analyze_sentiment(self, text: str) -> str:
        try:
            api_url = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"
            
            payload = {"inputs": text[:512]}
            response = requests.post(api_url, headers=self.headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                results = response.json()
                if isinstance(results, list) and len(results) > 0:
                    predictions = results[0]
                    top_prediction = max(predictions, key=lambda x: x['score'])
                    return top_prediction['label'].lower()
            
            return "neutral"
            
        except Exception as e:
            print(f"Sentiment analysis error: {e}")
            return "neutral"
    
    def _generate_explanation(self, text: str, confidence: float) -> str:
        reasons = []
        
        if confidence > 70:
            for pattern in FAKE_NEWS_PATTERNS:
                if re.search(pattern, text, re.IGNORECASE):
                    reasons.append("Contains sensational language or clickbait patterns")
                    break
            
            caps_ratio = sum(1 for c in text if c.isupper()) / (len(text) + 1)
            if caps_ratio > 0.3:
                reasons.append("Excessive use of capital letters")
            
            if text.count('!') > 3:
                reasons.append("Overuse of exclamation marks")
            
            if not reasons:
                reasons.append("AI model detected patterns commonly associated with misinformation")
        
        elif confidence > 40:
            reasons.append("Mixed signals detected - verify with additional sources")
        else:
            reasons.append("Content appears credible based on language patterns and structure")
            reasons.append("Contains factual tone and balanced presentation")
        
        return " | ".join(reasons) if reasons else "Analysis based on AI model predictions"
    
    def check_source_credibility(self, url: Optional[str]) -> Dict[str, any]:
        if not url:
            return {"status": "unknown", "notes": "No URL provided"}
        
        try:
            from urllib.parse import urlparse
            domain = urlparse(url).netloc.lower()
            
            for suspicious in SUSPICIOUS_DOMAINS:
                if suspicious in domain:
                    return {
                        "status": "suspicious",
                        "notes": f"Domain contains potentially unreliable keywords: {suspicious}"
                    }
            
            if domain.endswith('.gov') or domain.endswith('.edu'):
                return {
                    "status": "credible",
                    "notes": "Government or educational domain"
                }
            
            reputable = ['reuters.com', 'apnews.com', 'bbc.com', 'nytimes.com', 'washingtonpost.com']
            if any(rep in domain for rep in reputable):
                return {
                    "status": "credible",
                    "notes": "Known reputable news source"
                }
            
            return {
                "status": "neutral",
                "notes": "Domain not in known credible or suspicious lists - verify independently"
            }
            
        except Exception as e:
            return {"status": "error", "notes": f"Could not analyze domain: {str(e)}"}


ml_service = MLService()
