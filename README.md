# Task 1: Data Cleaning – Netflix Dataset

## 📌 Project Description
This project performs data cleaning on the Netflix dataset containing movies and TV shows.  
The raw dataset had issues like missing values, duplicates, inconsistent formats, and unstructured columns (e.g., duration).  
We cleaned and standardized the dataset for further analysis.

---

## 🛠️ Steps Performed
1. Loaded dataset (`raw_data.csv`)
2. Cleaned column headers (lowercase, underscores)
3. Converted datatypes:
   - `release_year` → integer
   - `date_added` → datetime
4. Handled missing values:
   - `director`, `cast`, `country`, `rating` → "Unknown"
   - `title` → "Unknown Title"
   - `description` → "No Description"
5. Removed duplicates based on `show_id`
6. Standardized categories:
   - Countries (`us`, `u.s.` → "united states")
   - Ratings (`TVMA` → "TV-MA`)
7. Processed `duration` column:
   - Split into `duration_value` (numeric) and `duration_unit` (`min` or `season`)
8. Saved cleaned dataset (`cleaned_dataset.csv`)
9. Generated summary report (`cleaning_summary.json`)

---

## 📊 Stats
- Rows before: 8,807
- Rows after: 8,807
- Duplicates removed: 0
- Missing values handled: see `cleaning_summary.json`

---

## 📂 Files
- `data/raw_data.csv` → raw dataset  
- `data/cleaned_dataset.csv` → cleaned dataset  
- `cleaning_code.py` → Python cleaning script  
- `cleaning_summary.json` → JSON cleaning report  

---

## 🚀 How to Run
1. Clone this repo:
   ```bash
   git clone https://github.com/<your-username>/task1-data-cleaning.git
   cd task1-data-cleaning