class ReportGenerator:

    def generate_summary(self, validation_result):
        return {
            "status": validation_result["status"],
            "missing_counters":
            len(validation_result["missing_counters"])
        }
