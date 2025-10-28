from flask import Flask, request, session, redirect, url_for
from datetime import timedelta

app = Flask (__name__)
app.secret_key = 'myapplication'
app.permanent_session_lifetime = timedelta(minutes = 5)

accounts = {
    'Alex' : 'alex@1',
    'BOB' : 'bob@2'
}

@app.route('/')
def home():

    if 'username' in session:
        return '<h3>This is your portal</h3>'
    return redirect(url_for('login'))

@app.route('/login',methods = ['POST','GET'])
def login():

    if request.method == 'POST':
        username = request.form.get('u_name')
        password = request.form.get('u_password')

        if username in accounts and accounts[username] == password:
            session['username'] = username
            session.permanent = True

            return redirect(url_for('home'))

    return '''
         <form method = 'POST'action = '/login'>
         <label for = 'username'>Name</label><br>
         <input type = 'text' id = 'username' name = 'u_name'><br>
         <label for ='password' >Password</label><br>
         <input type = 'password' id = 'password' name = 'u_password'><br>
         <input type = 'submit' value = 'Login'>
         
         </form>
    '''

@app.route('/course')
def course():
    if 'username' in session:
        return '<h3>This your course page</h3>'
    return redirect(url_for('login'))

@app.route('/logout')
def logout():

    if 'username' in session:
        session.pop('username')
    return redirect(url_for('login'))

app.run(debug=True)