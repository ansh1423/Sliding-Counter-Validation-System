class AuditRepository:

    def save_execution(self, result):
        return {
            "saved": True,
            "records": len(result)
            if isinstance(result, list)
            else 1
        }
