from flask import Flask,render_template
import requests

app=Flask(__name__)

@app.route('/')
def index():
    url="https://jsonplaceholder.typicode.com/posts"
    response=requests.get(url)

    posts=response.json()

    return render_template('index.html',posts=posts[:5])

if __name__=='__main__':
    app.run(host='0.0.0.0')