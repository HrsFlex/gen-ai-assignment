"""
Create a sample dataset for Streamlit Cloud deployment (GitHub-friendly size).
This script extracts the first 50,000 rows from the full dataset.
"""

import pandas as pd
import os

# Source path (full dataset)
source_path = r"c:\Users\HarshKumar\OneDrive - Blend 360\dataset\yellow_tripdata_2016-01.csv"

# Output path (project folder for git)
output_path = r"c:\Users\HarshKumar\OneDrive - Blend 360\Projects\dataset_sample.csv"

print("Creating sample dataset for Streamlit Cloud...")
print(f"Reading first 50,000 rows from: {source_path}")

# Read sample
df = pd.read_csv(source_path, nrows=50000)

# Save sample
df.to_csv(output_path, index=False)

# Get file size
file_size_mb = os.path.getsize(output_path) / (1024 * 1024)

print(f"\n✅ Sample dataset created!")
print(f"📊 Rows: {len(df):,}")
print(f"📋 Columns: {len(df.columns)}")
print(f"💾 File size: {file_size_mb:.2f} MB")
print(f"📁 Location: {output_path}")
print(f"\nThis file is small enough for GitHub (< 100 MB)")
