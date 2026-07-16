import flask
from flask import render_template
app = Flask(___name__)

@app.route('/')
def home():
    return render_tamplate('index.html')

if __name__ == '__main__':
    app.run()
