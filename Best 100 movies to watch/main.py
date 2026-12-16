import requests
from bs4 import BeautifulSoup

response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
content = response.text

soup = BeautifulSoup(content , "html.parser")

article_titles = soup.find_all(name="h3" , class_ = "title")
Movie_list = [title.getText() for title in article_titles]


with open("movies_list.txt","w") as file:
    file.write("\n".join(Movie_list[::-1]))