import openpyxl
import os

def get_test_data(sheet_name):
    # תיקיית root של הפרויקט
    base_dir = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_dir, "data", "data.xlsx")

    # טוען את הקובץ
    workbook = openpyxl.load_workbook(file_path)

    # בדיקה אם הגיליון קיים
    if sheet_name not in workbook.sheetnames:
        raise ValueError(
            f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
        )

    sheet = workbook[sheet_name]

    # מחזיר את הנתונים (מדלג על שורה 1)
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append(tuple(row))
    return data
