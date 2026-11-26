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

print(data['percentage_buitenwerk'])
#maak een extra kolom aan met succes_prediction waardes
data['succes_prediction'] = []

for i in range(len(data['succes'])):
        if data['percentage_buitenwerk'][i] > 0.6:
                if data['aantal_vrijwilligers'][i] < 1:
                        data['succes_prediction'].append(False)
                else:
                        data['succes_prediction'].append(True)
        else:
                data['succes_prediction'].append(False)



#tel de hoeveelheid keren dat die succes predictie overeen kwam met de waarde van succes
correct = 0
for i in range(len(data['succes'])):
        if data['succes'][i] == data['succes_prediction'][i]:
                correct += 1
print(f"{correct} / 99 = {round(correct/99*100, 1)}%")