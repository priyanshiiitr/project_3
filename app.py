from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'supersecretkey'

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        # In a real application, you would validate against a database.
        if request.form['username'] == 'admin' and request.form['password'] == 'password':
            flash('You were successfully logged in!', 'success')
            return render_template('welcome.html', username=request.form['username'])
        else:
            error = 'Invalid Credentials. Please try again.'
    return render_template('login.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)
