from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/hiking')
def hiking():
    return render_template('hiking.html')

@app.route('/kayaking')
def kayaking():
    return render_template('kayaking.html')

@app.route('/climbing')
def climbing():
    return render_template('climbing.html')

@app.route('/zipline')
def zipline():
    return render_template('zipline.html')

@app.route('/skiing')
def skiing():
    return render_template('skiing.html')

@app.route('/surfing')
def surfing():
    return render_template('surfing.html')

@app.route('/camping')
def camping():
    return render_template('camping.html')

@app.route('/biking')
def biking():
    return render_template('biking.html')

if __name__ == '__main__':
    app.run(debug=True)
