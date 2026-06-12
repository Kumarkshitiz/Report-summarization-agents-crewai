from report_summary.crew import ReportSummary

def run():
    inputs = {
    "topic": " Catboost and LightGBM and XGBoost comparison"
}
    my_crew = ReportSummary().crew()
    result = my_crew.kickoff(inputs=inputs)


if __name__ == "__main__":
    run()