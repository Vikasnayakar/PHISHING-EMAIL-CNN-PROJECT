# backend/format_data.py
import pandas as pd
import os

data_folder = "../data/"
all_files = [f for f in os.listdir(data_folder) if f.endswith('.csv')]

combined_list = []

print(f"Found {len(all_files)} files. Starting merge...")

for file in all_files:
    # Skip our target file if it already exists from a previous run
    if file == "emails.csv":
        continue
        
    print(f"Processing {file}...")
    df = pd.read_csv(os.path.join(data_folder, file))
    
    # Standardize column names based on common Kaggle formats
    df = df.rename(columns={
        "Email Text": "text",
        "Email Type": "label",
        "Body": "text",
        "text_combined": "text"
    })
    
    # Convert text labels to numbers if necessary
    if 'label' in df.columns and df['label'].dtype == object:
        df['label'] = df['label'].apply(lambda x: 1 if 'phishing' in str(x).lower() else 0)
    
    # Keep only what we need
    if 'text' in df.columns and 'label' in df.columns:
        combined_list.append(df[['text', 'label']])

# Merge everything into one DataFrame
final_df = pd.concat(combined_list, ignore_index=True).dropna()

# Save as our master training file
final_df.to_csv(os.path.join(data_folder, "emails.csv"), index=False)

print("-" * 30)
print(f"SUCCESS! Combined {len(all_files)} files.")
print(f"Total Emails: {len(final_df)}")
print(f"Phishing (1): {len(final_df[final_df['label'] == 1])}")
print(f"Safe (0): {len(final_df[final_df['label'] == 0])}")
print("Now run 'python train_model.py' to begin training.")