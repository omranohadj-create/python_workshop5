import openpyxl
from openpyxl import Workbook
import xml.etree.ElementTree as ET

# Step 1 & 2: Create a new Excel file with student data
wb = Workbook()
ws = wb.active
ws.title = "Students"

# Add headers
headers = ["Name", "Math", "Science"]
ws.append(headers)

# Step 3: Write at least 5 rows of student data
student_data = [
    ["Alice", 85, 90],
    ["Bob", 78, 82],
    ["Charlie", 92, 88],
    ["David", 75, 80],
    ["Eva", 88, 94],
]
for row in student_data:
    ws.append(row)

# Save the Excel file
wb.save("students.xlsx")

# Step 4: Re-open the same file
wb2 = openpyxl.load_workbook("students.xlsx")
ws2 = wb2.active

# Read all rows except headers
students = []
for row in ws2.iter_rows(min_row=2, values_only=True):
    name, math_score, science_score = row
    avg_score = (math_score + science_score) / 2
    students.append((name, avg_score))

# Print the name and average score
for name, avg in students:
    print(f"{name}: {avg:.2f}")

# Convert XLSX data into XML
root = ET.Element("Students")
for row in ws2.iter_rows(min_row=2, values_only=True):
    student_elem = ET.SubElement(root, "Student")
    name_elem = ET.SubElement(student_elem, "Name")
    name_elem.text = row[0]
    math_elem = ET.SubElement(student_elem, "Math")
    math_elem.text = str(row[1])
    science_elem = ET.SubElement(student_elem, "Science")
    science_elem.text = str(row[2])

# Write the XML to a file
tree = ET.ElementTree(root)
tree.write("students.xml", encoding='utf-8', xml_declaration=True)
