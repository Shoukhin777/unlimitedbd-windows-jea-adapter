# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_request(self):
        self.assertEqual(run(E)["request"]["cmdlet"],"Get-Service")
    def test_params(self):
        self.assertEqual(run(E)["request"]["parameters"],{"Name":"DemoService"})
    def test_not_allowed(self):
        self.assertRaises(ValueError,run,dict(E,requested_service="Other"))
    def test_injection(self):
        self.assertRaises(ValueError,run,dict(E,allowed_services=["a'; command"]))
    def test_case(self):
        self.assertEqual(run(dict(E,requested_service="demoservice"))["request"]["parameters"]["Name"],"DemoService")
    def test_role(self):
        self.assertIn("ValidateSet",run(E)["role_capability_psrc"]);self.assertNotIn("Invoke-Expression",run(E)["role_capability_psrc"])
