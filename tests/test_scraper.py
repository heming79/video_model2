import pytest
from unittest.mock import Mock, patch, MagicMock
from scraper.scraper import VideoModelScraper


class TestVideoModelScraper:
    def test_identify_provider(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        test_cases = [
            ('Google Veo 2 is the best model', 'Google'),
            ('Kling 3.0 Pro version', 'KlingAI'),
            ('OpenAI Sora 2 released', 'OpenAI'),
            ('Runway Gen-3 available now', 'Runway'),
            ('LTX-2 by Lightricks', 'Lightricks'),
            ('Wan 2.1 from Alibaba', 'Alibaba'),
            ('Tencent HunyuanVideo', 'Tencent'),
            ('Unknown Model XYZ', 'Unknown'),
        ]
        
        for text, expected in test_cases:
            result = scraper._identify_provider(text)
            assert result == expected, f"Failed for: {text}"
    
    def test_extract_model_name(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        test_cases = [
            ('HappyHorse-1.0 is great', 'HappyHorse-1.0'),
            ('Dreamina Seedance 2.0 720p model', 'Dreamina Seedance 2.0 720p'),
            ('Kling 3.0 1080p (Pro) version', 'Kling 3.0 1080p (Pro)'),
            ('Veo 2 from Google', 'Veo 2'),
            ('Sora 2 (December) release', 'Sora 2 (December)'),
            ('LTX-2 Fast performance', 'LTX-2 Fast'),
            ('Wan 2.5 Preview model', 'Wan 2.5 Preview'),
            ('Some random text without model', None),
        ]
        
        for text, expected in test_cases:
            result = scraper._extract_model_name(text)
            assert result == expected, f"Failed for: {text}"
    
    @patch('scraper.scraper.webdriver')
    def test_init_driver(self, mock_webdriver):
        mock_driver = Mock()
        mock_webdriver.Chrome.return_value = mock_driver
        
        with patch('scraper.scraper.Service') as mock_service:
            with patch('scraper.scraper.ChromeDriverManager') as mock_manager:
                mock_manager().install.return_value = '/path/to/chromedriver'
                
                scraper = VideoModelScraper(headless=True)
                
                assert scraper.driver is not None
                mock_webdriver.Chrome.assert_called_once()
    
    @patch('scraper.scraper.webdriver')
    def test_close(self, mock_webdriver):
        mock_driver = Mock()
        mock_webdriver.Chrome.return_value = mock_driver
        
        with patch('scraper.scraper.Service'):
            with patch('scraper.scraper.ChromeDriverManager'):
                scraper = VideoModelScraper()
                scraper.close()
                
                mock_driver.quit.assert_called_once()
                assert scraper.driver is None
    
    def test_categories_defined(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        assert 't2v' in scraper.CATEGORIES
        assert 'i2v' in scraper.CATEGORIES
        assert 'compare' in scraper.CATEGORIES
        
        assert scraper.CATEGORIES['t2v']['name'] == 'Text to Video'
        assert scraper.CATEGORIES['i2v']['name'] == 'Image to Video'
    
    def test_provider_logos_defined(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        major_providers = [
            'Alibaba', 'Google', 'OpenAI', 'KlingAI',
            'ByteDance Seed', 'Runway', 'PixVerse',
            'Vidu', 'Lightricks', 'MiniMax', 'Tencent'
        ]
        
        for provider in major_providers:
            assert provider in scraper.PROVIDER_LOGOS, f"Missing provider: {provider}"


class TestScraperDataExtraction:
    def test_extract_models_from_results_empty(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        results = {
            'providers': [],
            'models': [],
            'leaderboard': {
                't2v_no_audio': [],
                't2v_with_audio': [],
                'i2v_no_audio': [],
                'i2v_with_audio': [],
            },
            'compare_data': {}
        }
        
        models = scraper._extract_models_from_results(results)
        assert len(models) == 0
    
    def test_extract_models_from_results_with_data(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        results = {
            'providers': [],
            'models': [],
            'leaderboard': {
                't2v_no_audio': [
                    {
                        'model_name': 'Test Model 1',
                        'provider': 'Google',
                        'is_open_weight': False,
                    }
                ],
                't2v_with_audio': [
                    {
                        'model_name': 'Test Model 1',
                        'provider': 'Google',
                        'is_open_weight': False,
                    }
                ],
                'i2v_no_audio': [],
                'i2v_with_audio': [],
            },
            'compare_data': {}
        }
        
        models = scraper._extract_models_from_results(results)
        
        assert len(models) == 1
        assert models[0]['display_name'] == 'Test Model 1'
        assert models[0]['supports_audio'] is True
        assert models[0]['model_type'] == 't2v'
    
    def test_extract_model_from_row_invalid(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        class MockRow:
            def get_text(self):
                return 'Some text without model info'
        
        result = scraper._extract_model_from_row(MockRow())
        assert result is None
    
    def test_identify_provider_keywords(self):
        scraper = VideoModelScraper.__new__(VideoModelScraper)
        
        test_keywords = [
            ('wan 2.1 model', 'Alibaba'),
            ('seeduction tech', 'ByteDance Seed'),
            ('skyreels v4', 'Skywork AI'),
            ('pixverse ai', 'PixVerse'),
            ('luma dream machine', 'Luma Labs'),
            ('ltx 2.3 pro', 'Lightricks'),
            ('hugging face model', 'Hugging Face'),
            ('pika 3.0', 'Pika Art'),
            ('hunyuan video', 'Tencent'),
        ]
        
        for text, expected in test_keywords:
            result = scraper._identify_provider(text)
            assert result == expected, f"Failed for: {text}"
