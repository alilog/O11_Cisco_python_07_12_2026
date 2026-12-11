'''
what is webscraping?
Web scraping is the process of extracting data from websites.

tools if python for scraping are BeautifulSoup, Scrapy, and Requests.

BeautifulSoup is used for parsing HTML and XML documents.
Scrapy is a web crawling framework for extracting data.
Requests is used for making HTTP requests to fetch web pages.


why beautifulsoup?
BeautifulSoup is used for parsing HTML and XML documents, making it easier to extract specific data from web pages.
'''

# steps for web scraping using BeautifulSoup
# 1. Import the necessary libraries
# 2. Make an HTTP request to the target website using Requests
# 3. Parse the HTML content using BeautifulSoup
# 4. Extract the required data using BeautifulSoup methods like find, find_all, select, etc.
# 5. Store or process the extracted data as needed

# step 0 : install BeautifulSoup and Requests
# pip install beautifulsoup4 requests
# Example code for web scraping using BeautifulSoup
import requests
from bs4 import BeautifulSoup


url = 'https://quotes.toscrape.com/'  # Replace with the target website URL

response = requests.get(url)

# print(response.text)

soup = BeautifulSoup(response.text, 'html.parser')
# extract the div elements which applies a class called 'quote'
quotes = soup.find_all('div', class_='quote')
for i, quote in enumerate(quotes[:3]):
    print("="*60)
    text = quote.find('span', class_='text').text   
    author = quote.find('small', class_='author').text
    tags = [tag.text for tag in quote.find_all('a', class_='tag')]
    print(f'{i+1}. "{text[:40]}..." - {author}')
    print(f'Tags: {", ".join(tags)}')
    print("="*60)


# Assignment : https://jsonplaceholder.typicode.com/