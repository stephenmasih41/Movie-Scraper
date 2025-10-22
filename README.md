# 🎬 Movie Scraper - Day 45 of Python Bootcamp 🐍

Welcome to my **Day 45 Python Bootcamp project!** Today, I built a small script to scrape the **Empire Online Top 100 Movies** and save them to a text file.

---

## 🛠️ Technologies Used

- **Python 3** 🐍
- **BeautifulSoup** 🥣 – for parsing HTML
- **Requests** 🌐 – to fetch web pages

---

## 📖 What This Script Does

1. **Imports Required Libraries**

```python
from bs4 import BeautifulSoup
import requests
```

2. **Fetches the Webpage** 🌐

```python
response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
```

Uses `requests` to get the HTML content of the archived Empire Online movie list.

3. **Parses the HTML** 🥣

```python
soup = BeautifulSoup(response.content, "html.parser")
```

Creates a BeautifulSoup object to make HTML traversal easier.

4. **Finds All Movie Titles** 🎥

```python
movies = soup.find_all("h3", class_="title")
```

Looks for all `<h3>` tags with the class `"title"` – this contains all movie names.

5. **Cleans & Reverses the Movie List** 🔄

```python
movies_list = [" ".join(movie.getText().split()[1:]) for movie in movies][::-1]
```

- `.getText()` gets the text of each tag.
- `.split()[1:]` removes the ranking number (like `100)`).
- `' '.join(...)` combines the words back into a proper movie title.
- `[::-1]` reverses the list to show #1 at the top.

6. **Saves Movie Titles to `movies.txt`** 💾

```python
with open("movies.txt", "w", encoding="utf-8") as file:
    for movie in movies_list:
        file.write(movie + "\n")
```

- Writes each movie on a separate line.
- `encoding="utf-8"` ensures special characters like `é` are preserved.

---

## 📂 Output

A text file named `movies.txt` containing the **Top 100 Empire Movies**, one per line:

```
Stand By Me
Raging Bull
Amelie
Titanic
...
```

---

## 🚀 Key Learnings from Day 45

- How to **scrape websites using Python** 🌐
- How to **parse HTML with BeautifulSoup** 🥣
- How to **manipulate lists and clean text** ✨
- How to **save data to a text file** 💾

