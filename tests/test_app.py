import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app


class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        app.config['TESTING'] = True

    def test_live_page_renders_with_disabled_city_dropdown(self):
        response = self.client.get('/live')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('id="citySelect"', html)
        self.assertIn('disabled', html)
        self.assertIn('method="post"', html)

    def test_prediction_page_shows_today_and_yesterday_price_section(self):
        response = self.client.get('/predict')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Today's Petrol Price", html)
        self.assertIn("Yesterday's Petrol Price", html)
        self.assertIn("Difference", html)

    @patch("app.get_current_price")
    def test_live_page_falls_back_to_dataset_when_api_unavailable(self, mock_get_current_price):
        mock_get_current_price.return_value = None

        response = self.client.post('/live', data={"state": "Tamil Nadu", "city": "Chennai"})
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("₹ 100.8", html)
        self.assertIn("₹ 92.39", html)
        self.assertIn("Live API unavailable. Showing the latest available dataset price.", html)


if __name__ == '__main__':
    unittest.main()
