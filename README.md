# Job Listings Scraper 💼

A clean and lightweight Python web scraper that extracts job listings from the [Fake Python Jobs](https://realpython.github.io/fake-jobs/) board and saves the structured data into a CSV file.

> 🔗 **Project Page:** [(https://roadmap.sh/u/fabiorbuilds)] / [(https://roadmap.sh/projects/job-listings-scraper?fl=0)]

---

## 📋 Features

- Fetches live HTML content from `https://realpython.github.io/fake-jobs/`.
- Parses job cards to extract the **Job Title**, **Company Name**, **Location**, and **Job Details URL**.
- Handles basic edge cases gracefully (e.g., missing fields default to `N/A`, HTTP request errors are caught).
- Exports the extracted records cleanly into a UTF-8 encoded `jobs.csv` file.

---

## 🛠️ Tech Stack

- **Python 3.x**
- **[Requests](https://python-requests.org)** – for making HTTP requests to fetch the webpage.
- **[Beautiful Soup (`bs4`)](https://crummy.com)** – for parsing and navigating HTML elements.
- **[`csv` module](https://python.org)** – Python built-in module for writing structured CSV files.

---

## 🚀 How to Run

### 1. Prerequisites
Ensure you have **Python 3** installed on your system.

### 2. Clone the repository
```bash
git clone https://github.com/fabiorbuilds/job-listings-scraper.git
cd job-listings-scraper
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the scraper
```bash
python scraper.py
```

After running the script, a file named `jobs.csv` will be generated in the root directory containing all 100 extracted job listings.

---

## 📊 CSV Output Structure

The generated `jobs.csv` file contains the following columns:

| Column | Description | Example |
| :--- | :--- | :--- |
| `Job Title` | Title of the open position | `Senior Python Developer` |
| `Company Name` | Name of the hiring company | `Payne, Roberts and Davis` |
| `Location` | City and state code | `Stewartbury, AA` |
| `Job Details URL` | Direct link to the job details page | `https://github.io` |

---

## 🤝 Contributing & Feedback

This project was built as part of a web scraping challenge. Feel free to open an issue or submit suggestions for improvement!
