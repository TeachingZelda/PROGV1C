import csv
with open('vrijwilligers.csv') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        data = {}
        for header in headers:
                data[header] = []
        for row in reader:
                row[''] = int(row[''])
                row['jaar'] = int(row['jaar'])
                row['aantal_vrijwilligers'] = int(row['aantal_vrijwilligers'])
                row['aantal_uren'] = int(row['aantal_uren'])
                row['percentage_buitenwerk'] = float(row['percentage_buitenwerk'])
                row['actief'] = row['actief'] == 'True'
                row['succes'] = row['succes'] == 'True'
                for header in headers:
                    data[header].append(row[header])
print(sum(data['percentage_buitenwerk']) / len(data['percentage_buitenwerk']))
print(sorted(data['aantal_vrijwilligers'])[49])


