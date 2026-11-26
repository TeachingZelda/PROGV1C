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

successful = []
unsuccessful = []
for i in range(len(data['succes'])):
        if data['succes'][i]:
                successful.append(data['actief'][i])
        else:
                unsuccessful.append(data['actief'][i])
unsuccessful_freqs = Counter(unsuccessful)
successful_freqs = Counter(successful)

plt.bar(unsuccessful_freqs.keys(), unsuccessful_freqs.values(), width=0.5, label='Onsuccesvol')
# plt.show()
plt.bar(successful_freqs.keys(), successful_freqs.values(), width=0.5, align='edge', label='Succesvol')
plt.xticks([0, 1], ['False', 'True'])
plt.xlabel('Actief')
plt.ylabel('Frequentie')
plt.legend()
plt.show()
