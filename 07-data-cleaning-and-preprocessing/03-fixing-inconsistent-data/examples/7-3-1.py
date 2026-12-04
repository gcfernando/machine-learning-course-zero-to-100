from datetime import datetime
raw = '03/04/2025'
for fmt in ['%d/%m/%Y','%m/%d/%Y']:
    print(datetime.strptime(raw,fmt).date())
