import pandas as pd

class CounterValidator:

    def validate(self, dataframe):
        missing_columns = dataframe.columns[dataframe.isnull().all()].tolist()

        return {
            "status": "completed",
            "missing_counters": missing_columns,
            "total_columns": len(dataframe.columns)
        }
