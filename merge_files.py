import pandas as pd
import os

folder_path = r"C:\Users\ABDUL\OneDrive\Desktop\VillageDataNew"

all_data = []

for file in os.listdir(folder_path):
    if file.startswith("Cleaned_") and file.endswith(".xlsx"):
        file_path = os.path.join(folder_path, file)
        print(f"Merging {file}...")
        
        df = pd.read_excel(file_path)
        all_data.append(df)

master_df = pd.concat(all_data, ignore_index=True)

output_path = os.path.join(folder_path, "India_Master_Data.xlsx")
master_df.to_excel(output_path, index=False)

print("India Master Data created successfully!")