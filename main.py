from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import SleepAnalyser, GpaAnalyser

if __name__ == "__main__":
    my_file = 'global_university_students_performance_habits_10000.csv'
    
    fm = FileManager(my_file)
    if not fm.check_file():
        exit()
    
    fm.create_output_folder()

    dl = DataLoader(my_file)
    data = dl.load()
    
    if data:
        analysers = [SleepAnalyser(data[:10]), GpaAnalyser(data[:10])]
        
        print('\n--- Running Polymorphic Analysis ---')
        for a in analysers:
            print(a) # Вызов __str__
            a.analyse()
            a.print_results()
            print()

        main_analyser = SleepAnalyser(data)
        saver = ResultSaver(main_analyser.result, 'output/sleep_report.json')
        
        report = Report(main_analyser, saver)
        report.generate()