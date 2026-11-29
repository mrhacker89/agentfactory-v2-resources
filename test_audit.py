import unittest
import os
import json
import audit
import subprocess

class TestAudit(unittest.TestCase):
    def test_audit_generates_report(self):
        # Default run
        if os.path.exists("report.json"):
            os.remove("report.json")
        audit.audit_directory("report.json", 0)
        self.assertTrue(os.path.exists("report.json"))
        
        with open("report.json", "r") as f:
            data = json.load(f)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)

    def test_min_size_filtering(self):
        # Create a tiny test file
        tiny_file = "tiny.txt"
        with open(tiny_file, "w") as f:
            f.write("a")
        
        try:
            # Audit with large min-size to exclude the tiny file
            output_file = "filtered.json"
            audit.audit_directory(output_file, 1000)
            
            with open(output_file, "r") as f:
                data = json.load(f)
            
            # Ensure tiny_file is not in the report
            filenames = [f["name"] for f in data]
            self.assertNotIn(tiny_file, filenames)
        finally:
            if os.path.exists(tiny_file):
                os.remove(tiny_file)

    def test_custom_output_path(self):
        output_file = "custom_report.json"
        if os.path.exists(output_file):
            os.remove(output_file)
            
        audit.audit_directory(output_file, 0)
        self.assertTrue(os.path.exists(output_file))
        
        # Cleanup
        if os.path.exists(output_file):
            os.remove(output_file)

if __name__ == "__main__":
    unittest.main()
