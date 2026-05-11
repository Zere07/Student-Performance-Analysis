class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented: use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        if not self.students:
            return {}

        sleep_values = []
        for row in self.students:
            try:
                val = float(row.get('sleep_hours', 0))
                sleep_values.append(val)
            except (ValueError, TypeError):
                continue

        if not sleep_values:
            return {}

        avg_sleep = sum(sleep_values) / len(sleep_values)
        max_sleep = max(sleep_values)
        min_sleep = min(sleep_values)
        
        poor_sleep_count = len([s for s in sleep_values if s < 6])

        self.result = {
            "total_students": len(self.students),
            "average_sleep": round(avg_sleep, 2),
            "max_sleep": max_sleep,
            "min_sleep": min_sleep,
            "students_with_sleep_debt": poor_sleep_count
        }
        return self.result

    def print_results(self):
        print("SLEEP ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return f"SleepAnalyser: Sleep Habits Analysis, {len(self.students)} students"

class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = [float(row['GPA']) for row in self.students if row.get('GPA')]
        self.result = {
            "average_gpa": round(sum(gpas)/len(gpas), 2) if gpas else 0
        }
        return self.result

    def print_results(self):
        print("GPA QUICK STATS")
        super().print_results()