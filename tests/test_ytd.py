import unittest
import ytd
class TestDownloader(unittest.TestCase):
    def test_urls(self):
        self.assertTrue(ytd.valid_url('https://example.com/video'))
        self.assertFalse(ytd.valid_url('--help'))
        self.assertFalse(ytd.valid_url('file:///etc/passwd'))
    def test_quality(self):
        self.assertIn('bv[height<=1080]+ba/b[height<=1080]', ytd.video_args(1080))
    def test_audio(self):
        self.assertIn('bv+140+141', ytd.video_args(audio_id='140+141'))
    def test_hdr(self):
        self.assertIn('-S', ytd.video_args(hdr=True))
