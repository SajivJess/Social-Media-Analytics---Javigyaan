import unittest
from unittest.mock import Mock, patch


with patch.dict("sys.modules", gnews=Mock(), apify_client=Mock()):
    import app
    from services import twitter_service


class SearchTest(unittest.TestCase):
    def search(self, *responses):
        with patch.object(app, 'fetch_news_data', return_value=[{'title': 'alert'}]), \
             patch.object(app, 'fetch_facebook_data', return_value=[{}]), \
             patch.object(app, 'fetch_instagram_data', return_value=[{}]), \
             patch.object(twitter_service.requests, 'get', side_effect=responses) as get:
            response = app.app.test_client().post('/api/search', json={
                'location': {'city': 'Chennai'}, 'keywords': ['rain', 'flood', 'storm']
            })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['news']['count'], 1)
        self.assertEqual(response.json['facebook']['count'], 1)
        self.assertEqual(response.json['instagram']['count'], 1)
        return response.json['twitter'], get.call_count

    def test_first_keyword_gone_reports_outage(self):
        gone = Mock(status_code=410)
        gone.json.return_value = {'code': 'service_discontinued'}
        twitter, calls = self.search(gone, gone, gone)
        self.assertEqual(calls, 1)
        self.assertEqual(twitter['error'], 'service_discontinued')
        self.assertEqual(twitter['results'], [])

    def test_shutdown_keeps_earlier_posts_and_stops_the_batch(self):
        first = Mock(status_code=200)
        first.json.return_value = {'tweets': [{'id': '12', 'text': 'Rain'}]}
        gone = Mock(status_code=410)
        gone.json.return_value = {'code': 'service_discontinued'}
        twitter, calls = self.search(first, gone, gone)
        self.assertEqual(calls, 2)
        self.assertEqual(twitter['count'], 1)
        self.assertEqual(twitter['results'][0]['id'], '12')
        self.assertEqual(twitter['error'], 'service_discontinued')

    def test_empty_results_and_unrelated_errors_do_not_stop_other_keywords(self):
        empty = Mock(status_code=200)
        empty.json.return_value = {'tweets': []}
        other = Mock(status_code=410)
        other.json.return_value = {'code': 'removed'}
        twitter, calls = self.search(empty, other, empty)
        self.assertEqual(calls, 3)
        self.assertEqual(twitter, {'source': 'Twitter', 'count': 0, 'results': []})
