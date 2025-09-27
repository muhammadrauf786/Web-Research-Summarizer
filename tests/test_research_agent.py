import unittest
import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from research_agent import scrape_url

class TestResearchAgent(unittest.TestCase):
    @patch('research_agent.requests.get')
    def test_scrape_url(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.text = "<html><body><h1>Title</h1><p>Some content.</p><script>alert(1);</script></body></html>"
        mock_get.return_value = mock_resp
        
        text = scrape_url("http://mockurl.com")
        
        self.assertIn("Title", text)
        self.assertIn("Some content.", text)
        self.assertNotIn("alert(1);", text) # Script should be removed

if __name__ == '__main__':
    unittest.main()
