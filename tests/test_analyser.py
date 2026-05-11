import unittest
from analytics.analyser import SleepAnalyser

class TestAnalyser(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"GPA": "3.8", "sleep_hours": "8.0", "country": "USA"},
            {"GPA": "2.5", "sleep_hours": "5.0", "country": "India"},
            {"GPA": "3.9", "sleep_hours": "4.5", "country": "USA"},
            {"GPA": "3.5", "sleep_hours": "7.5", "country": "Canada"}
        ]

    def test_result_is_not_empty(self):
        analyser = SleepAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = SleepAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["total_students"], 4)

    def test_average_sleep(self):
        analyser = SleepAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["average_sleep"], 6.25)

    def test_sleep_debt_count(self):
        analyser = SleepAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["students_with_sleep_debt"], 2)

if __name__ == '__main__':
    unittest.main()