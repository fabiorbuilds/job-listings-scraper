import csv
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_FILE = "jobs.csv"


def scrape_jobs(url: str) -> list[dict]:
    """Fetch job listings from the target URL and extract structured details."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    results_container = soup.find(id="ResultsContainer")

    if not results_container:
        return []

    job_cards = results_container.find_all("div", class_="card-content")
    jobs = []

    for card in job_cards:
        title_elem = card.find("h2", class_="title")
        company_elem = card.find("h3", class_="company")
        location_elem = card.find("p", class_="location")

        # Find the "Apply" link which points to the job details page
        links = card.find_all("a", class_="card-footer-item")
        apply_url = "N/A"
        for link in links:
            if link.text.strip().lower() == "apply":
                apply_url = link.get("href", "N/A").strip()
                break

        jobs.append({
            "Job Title": title_elem.text.strip() if title_elem else "N/A",
            "Company Name": company_elem.text.strip() if company_elem else "N/A",
            "Location": location_elem.text.strip() if location_elem else "N/A",
            "Job Details URL": apply_url,
        })

    return jobs


def save_to_csv(jobs: list[dict], filename: str) -> None:
    """Save extracted job listings to a CSV file."""
    if not jobs:
        print("No job listings found to save.")
        return

    fieldnames = ["Job Title", "Company Name", "Location", "Job Details URL"]

    with open(filename, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(jobs)

    print(f"Successfully saved {len(jobs)} job listings to '{filename}'.")


def main() -> None:
    try:
        print(f"Fetching jobs from {URL}...")
        job_listings = scrape_jobs(URL)
        save_to_csv(job_listings, OUTPUT_FILE)
    except requests.RequestException as error:
        print(f"Error fetching the webpage: {error}")


if __name__ == "__main__":
    main()
