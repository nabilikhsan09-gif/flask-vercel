from flask import Flask, render_template

app = Flask(___name__)

@app.route('/')
def home():
    return render_trmplate('index.html')

if __name__ == '__main__':
    app.run()
