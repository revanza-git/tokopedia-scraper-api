from flask import Flask
from flask import render_template

from psql_utils import ConnectDatabase
from psql_utils import CountTokopediaItemWithSearchPhrase
from psql_utils import GetAllSearchPhrases
from psql_utils import SelectAllTokopediaItems
from psql_utils import SelectTokopediaItems

from base64 import b64encode

app = Flask(__name__)
engine = ConnectDatabase(user='scraper')


@app.route('/')
def index():
    search_phrases_and_counts = []
    search_phrases = GetAllSearchPhrases(engine)
    total_count = 0
    for search_phrase in search_phrases:
        count = CountTokopediaItemWithSearchPhrase(engine, search_phrase)
        search_phrases_and_counts.append((search_phrase, count))
        total_count = total_count + count

    return render_template("index.html",
                           search_phrases_and_counts=search_phrases_and_counts, total_count=total_count)


@app.route('/hello')
def hello():
    return 'Hello, World!'


@app.route('/all_tokopedia_items')
def all_tokopedia_items():
    items = SelectAllTokopediaItems(engine)
    for item in items:
        item.image = b64encode(item.image).decode('utf-8')

    return render_template("show_all_tokopedia_items.html", items=items)


@app.route('/tokopedia_items_<search_phrase>')
def tokopedia_items(search_phrase):
    items = SelectTokopediaItems(engine, search_phrase)
    for item in items:
        item.image = b64encode(item.image).decode('utf-8')

    return render_template("show_all_tokopedia_items.html", items=items)


if __name__ == '__main__':
    app.run(debug=True)
