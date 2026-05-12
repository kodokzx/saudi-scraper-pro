# Saudi Scraper Pro 🇸🇦🎓

![Saudi Scraper Pro](static/bg.png)

**Saudi Scraper Pro** is an automated, web-based data extraction tool designed to scrape university program data from the official [Study in Saudi](https://studyinsaudi.sa) website. It comes with a modern, glassmorphism-styled UI and is built to be easily deployable on cloud platforms like Vercel.

## 🌟 Features
- **Automated Scraping:** Easily extract academic programs, degrees, cities, language of instruction, and target demographics.
- **Financial Details:** Automatically captures scholarship information (e.g., Full/Partial scholarships), original tuition fees, and discounted prices.
- **Modern Web UI:** A beautiful, responsive, and interactive frontend built with HTML/CSS featuring a Middle-Eastern architectural aesthetic.
- **Export Capabilities:** Instantly download scraped data into clean `.json` or `.csv` files for further analysis.
- **Excel Compatible:** The generated CSV uses proper formatting and BOM (`\uFEFF`) to perfectly handle Arabic characters in Microsoft Excel.

## 🚀 Tech Stack
- **Backend:** Python, Flask
- **Scraping Engine:** BeautifulSoup4, Requests
- **Frontend:** Vanilla HTML, CSS (Glassmorphism), JavaScript
- **Deployment:** Vercel Ready

## ⚙️ How to Run Locally

1. Clone this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Flask application:
   ```bash
   python app.py
   ```
   *(Alternatively, Windows users can simply double-click the `run_ui.bat` file).*
4. Open your browser and navigate to `http://127.0.0.1:5000`.

## 🌐 Deploy to Vercel
This project is configured out-of-the-box for Vercel Serverless Functions. Simply import this repository into your Vercel dashboard and it will automatically deploy the Flask app.

## 📝 Disclaimer
This tool is built for educational and analytical purposes. Please ensure your usage complies with the target website's Terms of Service and local data regulations.
