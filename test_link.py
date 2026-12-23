import unittest
from pathlib import Path
from xml.etree import ElementTree

class NavigationTest(unittest.TestCase):
    def test_contact_destination(self):
        link = ElementTree.fromstring(Path("index.html").read_text())
        self.assertEqual(link.get("href"), "/contact")
