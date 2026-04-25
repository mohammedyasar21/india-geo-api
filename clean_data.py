import pandas as pd
import os

folder_path = r"C:\Users\ABDUL\OneDrive\Desktop\VillageDataNew"

for file in os.listdir(folder_path):
    if (file.endswith(".xlsx") or file.endswith(".xls")) and not file.startswith("Cleaned_"):
        file_path = os.path.join(folder_path, file)

        print(f"Processing {file}...")

        try:
            df = pd.read_excel(file_path)
            df.columns = df.columns.str.strip()

            df = df.drop_duplicates()

            required_cols = ['STATE NAME', 'DISTRICT NAME', 'SUB-DISTRICT NAME', 'Area Name']

            if all(col in df.columns for col in required_cols):
                df = df.dropna(subset=required_cols)
            else:
                print(f"Skipping {file} due to different columns")
                continue

            df['Formatted Address'] = (
                df['Area Name'].astype(str) + ", " +
                df['SUB-DISTRICT NAME'].astype(str) + ", " +
                df['DISTRICT NAME'].astype(str) + ", " +
                df['STATE NAME'].astype(str) + ", India"
            )

            filename = os.path.splitext(file)[0] + ".xlsx"
            output_path = os.path.join(folder_path, "Cleaned_" + filename)

            df.to_excel(output_path, index=False)

        except Exception as e:
            print(f"Error processing {file}: {e}")

print("All files cleaned successfully!")