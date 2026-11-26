import csv
from collections import Counter
import matplotlib.pyplot as plt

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

frequencies = Counter(data['aantal_uren'])
plt.bar(frequencies.keys(), frequencies.values())
plt.xlabel('Aantal vrijwilligers')
plt.ylabel('Frequentie')
plt.show()
