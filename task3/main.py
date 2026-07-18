from python_files.task1 import clean_data
from python_files.task2_1 import define_kpis
from python_files.task2_2 import generate_charts
from python_files.task3 import dashboard_summary

def main():
    df = clean_data()
    df, kpis = define_kpis(df)
    generate_charts(df)
    dashboard_summary(df)

if __name__ == "__main__":
    main()
