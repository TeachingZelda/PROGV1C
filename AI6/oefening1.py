import csv
with open('vrijwilligers.csv') as f:
    reader = csv.DictReader(f)
    headers = reader.fieldnames
    data = {}

    for header in headers:
        data[header] = []

    for row in reader:
        for header in headers:
             data[header].append(row[header])
print(len(set(data['project'])))
