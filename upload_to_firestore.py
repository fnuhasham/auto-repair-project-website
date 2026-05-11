import pandas as pd
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize with application default credentials
app = firebase_admin.initialize_app()
db = firestore.client()

# Load the CSV
df = pd.read_csv('reviews_clean.csv')

# Upload first 500 rows
df = df.head(500)

print(f"Uploading {len(df)} reviews to Firestore...")

for i, row in df.iterrows():
    doc = {col: str(row[col]) for col in df.columns}
    db.collection('reviews').add(doc)
    if i % 50 == 0:
        print(f"Uploaded {i} reviews...")

print("Done!")