from datetime import datetime
a = datetime.fromisoformat('2025-06-02T09:00:00+02:00')
b = datetime.fromisoformat('2025-06-02T08:00:00+00:00')
print((b-a).total_seconds()/3600)
