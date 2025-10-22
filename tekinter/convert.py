import csv
import json
with open(csv_file_path, mode='r', encoding='utf-8') as csv_file:
    data = list(csv.DictReader(csv_file))
with open(json_file_path, mode='w' , encoding='utf-8') as json_file: 
    json.dump(data, json_file, indent=4)