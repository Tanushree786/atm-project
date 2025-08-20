from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
data = {}

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        pin = request.form['pin']
        data[username] = {"password": password, "pin": pin, "balance": 1000}
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        pin = request.form['pin']
        if username in data and data[username]['password'] == password and data[username]['pin'] == pin:
            return redirect(url_for('dashboard', username=username))
        else:
            error = "Invalid credentials"
    return render_template('login.html', error=error)

@app.route('/dashboard/<username>')
def dashboard(username):
    return render_template('dashboard.html', username=username, balance=data[username]['balance'])

@app.route('/deposit/<username>', methods=['POST'])
def deposit(username):
    amount = float(request.form['amount'])
    data[username]["balance"] += amount
    return redirect(url_for('dashboard', username=username))

@app.route('/withdraw/<username>', methods=['POST'])
def withdraw(username):
    amount = float(request.form['amount'])
    if amount > data[username]["balance"]:
        return "Insufficient balance"
    else:
        data[username]["balance"] -= amount
        return redirect(url_for('dashboard', username=username))

if __name__ == '__main__':
    app.run(debug=True)
