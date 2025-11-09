Web Scraping & Data Management using Scrapy and Django

-Overview

This project is built using Scrapy and Django to automate the process of extracting structured data from websites and managing it efficiently.
The Scrapy spider collects the data and stores it in a JSON file, while Django provides a framework to display, analyze, or further process the scraped information.

-Features

Web scraping with Scrapy

Extracted data saved automatically in JSON format

Integration with Django for viewing or managing the scraped data

Configurable spider to scrape multiple pages or sites

Easy-to-extend codebase for additional data fields or sources

-Tech Stack

Backend: Django 5.x
Scraping Framework: Scrapy
Language: Python 3.x
Data Format: JSON

Installation & Setup
1 Clone the Repository
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name

2️ Create a Virtual Environment
python -m venv venv
source venv/bin/activate    # For Linux/Mac
venv\Scripts\activate       # For Windows

3️ Install Dependencies
pip install -r requirements.txt

4️ Run Scrapy Spider
cd scrapy_app
scrapy crawl my_spider -o output/scraped_data.json


 The scraped data will be saved in the output/scraped_data.json file.

5️ Run Django Server
cd ../django_app
python manage.py migrate
python manage.py runserver
