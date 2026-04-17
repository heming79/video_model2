import time
import re
import json
from datetime import datetime
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
from config import Config


class VideoModelScraper:
    BASE_URL = "https://artificialanalysis.ai/video"
    
    CATEGORIES = {
        't2v': {'url': '/leaderboard/text-to-video', 'name': 'Text to Video'},
        'i2v': {'url': '/leaderboard/image-to-video', 'name': 'Image to Video'},
        'compare': {'url': '/models', 'name': 'Compare Models'}
    }
    
    PROVIDER_LOGOS = {
        'Alibaba': 'Alibaba',
        'ByteDance Seed': 'ByteDance Seed',
        'KlingAI': 'KlingAI',
        'Skywork AI': 'Skywork AI',
        'xAI': 'xAI',
        'Vidu': 'Vidu',
        'Google': 'Google',
        'PixVerse': 'PixVerse',
        'Runway': 'Runway',
        'Luma Labs': 'Luma Labs',
        'MiniMax': 'MiniMax',
        'Lightricks': 'Lightricks',
        'Hugging Face': 'Hugging Face',
        'Pika Art': 'Pika Art',
        'Pruna AI': 'Pruna AI',
        'Moonvalley': 'Moonvalley',
        'Tencent': 'Tencent',
        'GitHub': 'GitHub',
        'Leonardo.Ai': 'Leonardo.Ai',
        'Genmo': 'Genmo',
        'Krea': 'Krea',
        'Haiper': 'Haiper',
        'StepFun': 'StepFun',
        'Z AI': 'Z AI',
        'Open Source': 'Open Source',
    }
    
    def __init__(self, headless: bool = True, timeout: int = 30):
        self.headless = headless
        self.timeout = timeout
        self.driver = None
        self._init_driver()
    
    def _init_driver(self):
        options = Options()
        if self.headless:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.implicitly_wait(5)
    
    def close(self):
        if self.driver:
            self.driver.quit()
            self.driver = None
    
    def wait_for_element(self, by, value, timeout: int = None):
        timeout = timeout or self.timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
    
    def scrape_all(self) -> Dict:
        results = {
            'providers': [],
            'models': [],
            'leaderboard': {
                't2v_no_audio': [],
                't2v_with_audio': [],
                'i2v_no_audio': [],
                'i2v_with_audio': [],
            },
            'compare_data': {
                't2v_no_audio': [],
                't2v_with_audio': [],
                'i2v_no_audio': [],
                'i2v_with_audio': [],
            }
        }
        
        providers = self._scrape_providers_from_leaderboard()
        results['providers'] = providers
        
        t2v_no_audio = self._scrape_leaderboard('t2v', with_audio=False)
        results['leaderboard']['t2v_no_audio'] = t2v_no_audio
        
        t2v_with_audio = self._scrape_leaderboard('t2v', with_audio=True)
        results['leaderboard']['t2v_with_audio'] = t2v_with_audio
        
        compare_data = self._scrape_compare_page()
        results['compare_data'] = compare_data
        
        results['models'] = self._extract_models_from_results(results)
        
        return results
    
    def _scrape_providers_from_leaderboard(self) -> List[Dict]:
        providers = []
        seen_providers = set()
        
        for provider_name, display_name in self.PROVIDER_LOGOS.items():
            if provider_name not in seen_providers:
                providers.append({
                    'name': provider_name.lower().replace(' ', '_'),
                    'display_name': display_name,
                    'logo_url': None,
                    'website': None,
                    'description': None
                })
                seen_providers.add(provider_name)
        
        return providers
    
    def _scrape_leaderboard(self, category: str, with_audio: bool = False) -> List[Dict]:
        cat_info = self.CATEGORIES.get(category)
        if not cat_info:
            return []
        
        url = f"{self.BASE_URL}{cat_info['url']}"
        self.driver.get(url)
        time.sleep(3)
        
        try:
            audio_radio = self.driver.find_element(
                By.XPATH, 
                f'//input[@type="radio"][@value="{("with_audio" if with_audio else "no_audio")}"]'
            )
            self.driver.execute_script("arguments[0].click();", audio_radio)
            time.sleep(2)
        except:
            pass
        
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        
        models = self._parse_leaderboard_models()
        
        for model in models:
            model['category'] = category
            model['with_audio'] = with_audio
        
        return models
    
    def _parse_leaderboard_models(self) -> List[Dict]:
        models = []
        soup = BeautifulSoup(self.driver.page_source, 'html.parser')
        
        model_rows = soup.find_all('tr') or soup.select('[role="row"]')
        
        for row in model_rows:
            try:
                model_data = self._extract_model_from_row(row)
                if model_data:
                    models.append(model_data)
            except Exception as e:
                continue
        
        return models
    
    def _extract_model_from_row(self, row) -> Optional[Dict]:
        try:
            text = row.get_text()
            if not text or 'Elo' in text or 'Rank' in text or 'Score' in text:
                return None
            
            elo_match = re.search(r'(\d{3,4})\s*Elo', text)
            rank_match = re.search(r'(?:#|Rank\s*)?(\d+)', text)
            open_weight = 'Open Weight' in text or 'open weights' in text.lower()
            
            provider = self._identify_provider(text)
            
            model_name = self._extract_model_name(text)
            if not model_name:
                return None
            
            return {
                'model_name': model_name,
                'provider': provider,
                'elo_score': int(elo_match.group(1)) if elo_match else None,
                'elo_rank': int(rank_match.group(1)) if rank_match else None,
                'is_open_weight': open_weight,
                'price_per_minute': None,
                'generation_time': None,
            }
        except:
            return None
    
    def _identify_provider(self, text: str) -> str:
        text_lower = text.lower()
        
        provider_keywords = {
            'Alibaba': ['alibaba', 'wan', 'alibaba-ath'],
            'ByteDance Seed': ['bytedance', 'seed', 'seeduction'],
            'KlingAI': ['kling'],
            'Skywork AI': ['skywork', 'skyreels'],
            'xAI': ['xai'],
            'Vidu': ['vidu'],
            'Google': ['google', 'veo'],
            'PixVerse': ['pixverse'],
            'Runway': ['runway', 'gen'],
            'Luma Labs': ['luma'],
            'MiniMax': ['minimax'],
            'Lightricks': ['lightricks', 'ltx'],
            'Hugging Face': ['hugging'],
            'Pika Art': ['pika'],
            'Tencent': ['tencent', 'hunyuan'],
            'OpenAI': ['openai', 'sora'],
        }
        
        for provider, keywords in provider_keywords.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return provider
        
        return 'Unknown'
    
    def _extract_model_name(self, text: str) -> Optional[str]:
        patterns = [
            r'(HappyHorse[-\d\.]+)',
            r'(Dreamina\s+Seedance[-\d\.\s\w]*)',
            r'(Kling\s+[\d\.\s\w\(\)]+)',
            r'(SkyReels\s+V?\d+)',
            r'(Vidu\s+Q?\d+)',
            r'(Veo\s+[\d\.]+)',
            r'(PixVerse\s+V?\d+)',
            r'(LTX[-\d\.\s\w]+)',
            r'(Sora\s+[\d\(\)\w]+)',
            r'(Wan\s+[\d\.\s\w]+)',
            r'(HunyuanVideo[-\d\.\s\w]*)',
            r'(Pika\s+[\d\.\w]+)',
            r'(Runway\s+Gen[\d\s\w]*)',
            r'(Seedance[-\d\.\s\w]+)',
            r'(Hailuo\s+[\d\.]+)',
            r'(grok-imagine-video)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _scrape_compare_page(self) -> Dict:
        url = f"{self.BASE_URL}/models"
        self.driver.get(url)
        time.sleep(3)
        
        results = {
            't2v_no_audio': [],
            't2v_with_audio': [],
            'i2v_no_audio': [],
            'i2v_with_audio': [],
        }
        
        tab_selectors = {
            'Text to Video': 't2v_no_audio',
            'Image to Video': 'i2v_no_audio',
            'Text to Video (with Audio)': 't2v_with_audio',
            'Image to Video (with Audio)': 'i2v_with_audio',
        }
        
        for tab_name, result_key in tab_selectors.items():
            try:
                tab = self.driver.find_element(
                    By.XPATH, 
                    f'//*[contains(text(), "{tab_name}")]/ancestor::button'
                )
                self.driver.execute_script("arguments[0].click();", tab)
                time.sleep(2)
                
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)
                
                data = self._parse_compare_data()
                results[result_key] = data
            except Exception as e:
                continue
        
        return results
    
    def _parse_compare_data(self) -> List[Dict]:
        data_points = []
        soup = BeautifulSoup(self.driver.page_source, 'html.parser')
        
        charts = soup.select('[class*="chart"], [class*="graph"], svg')
        
        for chart in charts:
            try:
                text = chart.get_text()
                numbers = re.findall(r'(\d+(?:\.\d+)?)', text)
                
                for i, num in enumerate(numbers):
                    try:
                        value = float(num)
                        data_points.append({
                            'data_type': 'chart_value',
                            'value': value,
                            'position': i,
                        })
                    except:
                        continue
            except:
                continue
        
        return data_points
    
    def _extract_models_from_results(self, results: Dict) -> List[Dict]:
        models_dict = {}
        
        for category, entries in results['leaderboard'].items():
            for entry in entries:
                model_name = entry.get('model_name')
                if model_name and model_name not in models_dict:
                    models_dict[model_name] = {
                        'name': model_name.lower().replace(' ', '_').replace('-', '_'),
                        'display_name': model_name,
                        'provider': entry.get('provider', 'Unknown'),
                        'is_open_weight': entry.get('is_open_weight', False),
                        'supports_audio': category.endswith('with_audio'),
                        'model_type': 't2v' if 't2v' in category else 'i2v',
                    }
                elif model_name:
                    if category.endswith('with_audio'):
                        models_dict[model_name]['supports_audio'] = True
        
        return list(models_dict.values())
