import csv

import requests
from requests.exceptions import HTTPError
import pandas as pd
from bs4 import BeautifulSoup

#I'll be using this url to the project
URL = "https://github.com/trending"
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36"}

#Function to extract the HTML font:
def crawl_website(url : str) -> str:
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except HTTPError as exc:
        print(exc)
        return ""

#Excracting the HTML font from the url
website_content = crawl_website(URL)

#Transforming the website_content to an navigable object:
website_page = BeautifulSoup(website_content, "html.parser")

#The data will be include in this list:
extracted_content = []

#Excracting all elements of interest:
content = website_page.find_all("article", class_="Box-row")

#Getting all data from content:
for rank,column in enumerate(content[:10], start=1):
    #Getting the project names:
    project_names = ' '.join(column.find('h2', class_="h3 lh-condensed").text.strip().split())
    #Getting the number of stars today
    project_starstoday = int(column.find("span", class_= "d-inline-block float-sm-right").text.strip().split()[0].replace(",", ""))
    #Getting the programming language:
    project_language = column.find('span', itemprop="programmingLanguage")
    project_language = project_language.text.strip() if project_language else "uninformed"  
    #Getting the total of stars and forks of the project (Because they're in them same tag class):
    total_stars_forks = column.find_all("a", class_="tmp-mr-3 Link Link--muted d-inline-block")
    project_totalstars = int(total_stars_forks[0].text.strip().replace(",",""))
    project_forks = int(total_stars_forks[1].text.strip().replace(",",""))
    #Appending the collected data to the initial list:
    extracted_content.append([rank,project_names,project_language,project_totalstars,project_starstoday,project_forks])

#Creating a DataFrame with the data collected:
github_info_df = pd.DataFrame(
    extracted_content, 
    columns=[
        "Rank",
        "Project Name",
        "Language",
        "Total Stars",
        "Stars Today",
        "Forks"]
)

#Creating .csv file with pandas and error handling:
try:
    github_info_df.to_csv("github.csv", sep=";", index=False)
    print(".csv file created successfully.")
except Exception as exc:
    print(f"The file could not be created. Error: {exc}")