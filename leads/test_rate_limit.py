from unittest.mock import patch

from django.core.cache import cache
from django.test import RequestFactory, SimpleTestCase

from .views import _submission_cache_key, record_submission, too_many_submissions


class LeadRateLimitCacheTests(SimpleTestCase):
    def setUp(self):
        cache.clear()
        self.request = RequestFactory().post(
            "/enquiry/",
            REMOTE_ADDR="203.0.113.10",
        )

    def tearDown(self):
        cache.clear()

    def test_accepted_submissions_increment_the_visitor_counter(self):
        record_submission(self.request)
        record_submission(self.request)
        self.assertEqual(cache.get(_submission_cache_key(self.request)), 2)

    def test_limit_is_reached_after_five_accepted_submissions(self):
        for _ in range(5):
            record_submission(self.request)
        self.assertTrue(too_many_submissions(self.request))

    @patch("leads.views.cache.incr", side_effect=ValueError)
    @patch("leads.views.cache.add", side_effect=[False, True])
    def test_expired_counter_is_recreated_after_increment_race(self, mock_add, mock_incr):
        record_submission(self.request)
        self.assertEqual(mock_add.call_count, 2)
        mock_incr.assert_called_once()
