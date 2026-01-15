import json

from datetime import datetime

def write_data(data):
    """Writes fetched data to a file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('exchange_data.json', 'a') as f:
        f.write(f'"timestamp": "{timestamp}", ')
        json.dump(data, f)
        f.write('\n')