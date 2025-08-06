from flask import Flask, request, render_template, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory number storage
number_storage = []

@app.route('/')
def ntg():
    return redirect(url_for('home'))

@app.route('/home', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        number = (request.form['user_input'])
        number_storage.append(number)
        return redirect(url_for('home'))
    return render_template('index.html')

@app.route('/data')
def get_data():
    return jsonify(number_storage)

if __name__ == '__main__':
    app.run(debug=True)
