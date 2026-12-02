import unittest
import neon
class TestNeon(unittest.TestCase):
    def test_progress(self):
        self.assertIn('42.5%',neon.progress('YTD_PROGRESS|42.5%|1MiB/s|00:10'))
    def test_unknown(self):
        self.assertIn('--%',neon.progress('YTD_PROGRESS|NA|NA|NA'))
    def test_other(self):
        self.assertIsNone(neon.progress('[Merger] merging'))
