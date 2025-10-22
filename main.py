#Imports
from bs4 import BeautifulSoup
import requests

#Request
response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")

#Soup Object
soup = BeautifulSoup(response.content,"html.parser")

#Movie Names
movies = soup.find_all("h3", class_="title")

#Movie List
movies_list = [" ".join(movie.getText().split()[1:]) for movie in movies][::-1]

# .txt file
with open("movies.txt","w",encoding="utf-8") as file:
    for movie in movies_list:
        file.write(movie + "\n")


