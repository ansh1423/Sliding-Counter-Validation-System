import pandas as pd

class CSVParser:

    def load_file(self, file_path):
        return pd.read_csv(file_path)
