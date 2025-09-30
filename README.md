# News-Scraper
This project is a Python script that scrapes the latest news headlines from Google News and saves them into a CSV file. It uses **Selenium** to handle dynamic content and infinite scrolling.

---

## Features

- Scrapes news headlines from Google News.
- Automatically scrolls to load all headlines.
- Saves the results into a CSV file (`news.csv`).
- Optional: captures both headlines and article URLs.

---

## Technologies Used

- Python 3.x
- Selenium
- Pandas
- Google Chrome WebDriver

---

## Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd <repository-folder>
```
# Install required packages

```
pip install selenium pandas
Download ChromeDriver
```
Ensure you have Google Chrome installed.

Download the compatible ChromeDriver: ChromeDriver Download

Place it in a folder included in your system PATH or specify the path in the script.
---
## Usage
Open the script news_scraper.py.

## Run the script:

```bash
python news_scraper.py
After the script finishes, you will find a CSV file news.csv containing the headlines.
```
## Example CSV Output
```
Headline
Example News Headline 1
Example News Headline 2
Example News Headline 3

(Optional: If you include URLs, the CSV will have a second column URL.)
```
## Notes
Google News frequently updates its HTML structure, so the script may need minor updates if scraping stops working.

The script currently uses a simple scroll method; very long pages may take a while to load fully.

## License
This project is open-source and free to use under the MIT License.

yaml
Copy code
