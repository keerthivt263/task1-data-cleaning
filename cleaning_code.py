import pandas as pd
import json
import re

# ============================
# 1. Load dataset
# ============================
df_raw = pd.read_csv("data/netflix_titles.csv", low_memory=False)
df = df_raw.copy()

# ============================
# 2. Clean column headers
# ============================
df.columns = (df.columns
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
                .str.replace(r"[^0-9a-z_]", "", regex=True))

# ============================
# 3. Fix data types
# ============================
# Convert release_year to int
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")

# Convert date_added to datetime
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# ============================
# 4. Handle missing values
# ============================
# Categorical/text → "Unknown"
for col in ["director", "cast", "country", "rating"]:
    df[col] = df[col].fillna("Unknown")

# Title/description should not be empty
df["title"] = df["title"].fillna("Unknown Title")
df["description"] = df["description"].fillna("No Description")

# ============================
# 5. Remove duplicates
# ============================
before = len(df)
df = df.drop_duplicates(subset=["show_id"])
after = len(df)

# ============================
# 6. Standardize categories
# ============================
# Clean country values
df["country"] = df["country"].astype(str).str.strip().str.lower()

country_map = {
    "us": "united states",
    "usa": "united states",
    "u.s.": "united states",
    "united states of america": "united states",
    "uk": "united kingdom",
}
df["country"] = df["country"].replace(country_map)

# Clean rating values
df["rating"] = df["rating"].astype(str).str.upper().str.strip()
df["rating"] = df["rating"].replace({
    "TVMA": "TV-MA",
    "TV14": "TV-14",
    "TVPG": "TV-PG",
    "NAN": "Unknown"
})

# ============================
# 7. Process duration column
# ============================
# Split into numeric and type (minutes/seasons)
def split_duration(val):
    if pd.isna(val):
        return None, None
    match = re.match(r"(\d+)\s*(\w+)", str(val))
    if match:
        return int(match.group(1)), match.group(2).lower()
    return None, None

df[["duration_value", "duration_unit"]] = df["duration"].apply(lambda x: pd.Series(split_duration(x)))

# ============================
# 8. Save outputs
# ============================
df.to_csv("data/cleaned_dataset.csv", index=False)

report = {
    "rows_before": len(df_raw),
    "rows_after": len(df),
    "duplicates_removed": before - after,
    "missing_summary": df.isnull().sum().to_dict(),
    "columns": df.columns.tolist()
}

with open("cleaning_summary.json", "w") as f:
    json.dump(report, f, indent=2)

print("✅ Cleaning complete! Cleaned dataset saved in data/cleaned_dataset.csv")
