from PIL import Image
import pandas as pd
import requests
import csv

def process_image(image_path):
    img = Image.open(image_path)
    print("Image Details:")
    print("Format:", img.format)
    print("Size:", img.size)
    print("Mode:", img.mode)

def process_csv(csv_path):
    df = pd.read_csv(csv_path)
    print("\nCSV File Columns:", df.columns.tolist())
    print("Data Types:\n", df.dtypes)
    return df

def process_excel(excel_path):
    df = pd.read_excel(excel_path)
    print("\nExcel File Preview:\n", df.head())

    def calculate_averages(df):
        df['Average'] = df.iloc[:, 1:].mean(axis=1)
        return df

    return calculate_averages(df)

def process_json_from_api(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print("\nJSON from API (https://disease.sh):")
        print("Updated:", data['updated'])
        print("Total Cases:", data['cases'])
        print("Deaths:", data['deaths'])
        print("Recovered:", data['recovered'])
        return {
            "TotalCases": data['cases'],
            "Deaths": data['deaths'],
            "Recovered": data['recovered']
        }
    else:
        print("Failed to fetch API data.")
        return {}

def save_summary_to_csv(df, summary_data, output_path):
    df.to_csv(output_path, index=False)
    print(f"\nProcessed Excel data saved to: {output_path}")

    with open(output_path, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([])
        writer.writerow(['--- COVID-19 Global Summary ---'])
        for key, value in summary_data.items():
            writer.writerow([key, value])
    print("COVID-19 summary appended to the same CSV.")

image_path = r"C:\Users\Asus\OneDrive\Desktop\Documents\5th SEM\Data Science\tamil.jpg"
csv_path = r"C:\Users\Asus\OneDrive\Desktop\Documents\5th SEM\Data Science\students.csv"
excel_path = r"C:\Users\Asus\OneDrive\Desktop\Documents\5th SEM\Data Science\student_marks.xlsx"
json_url = 'https://disease.sh/v3/covid-19/all' 
output_csv = r"C:\Users\Asus\OneDrive\Desktop\Documents\5th SEM\Data Science\processed_data.csv"
import os

process_image(image_path)
csv_data = process_csv(csv_path)
excel_data = process_excel(excel_path)
json_summary = process_json_from_api(json_url)
save_summary_to_csv(excel_data, json_summary, output_csv)