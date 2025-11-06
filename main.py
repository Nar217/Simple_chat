from flask import Flask
from flask import render_template ,request, redirect,url_for,session
from models import *
import hashlib
import datetime

app = Flask(__name__)
app.secret_key = 'SECRET_KEY'

@app.before_request
def save_user_request():
    username = session.get('username')
    if username:
        user = User.get_or_none(User.username == username)
    else:
        user = None
    request.user = user

@app.route("/",methods=["GET","POST"])
def base():
    return render_template("base.html")

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        name = request.form.get('name')
        surname = request.form.get('surname')

        if User.select().where(User.username == username).exists():
            return render_template('singup.html')
        if User.select().where(User.email == email).exists():
            return render_template('singup.html')

        User.create(
            username=username,
            name=name,
            surname=surname,
            email=email,
            password=hashlib.sha256(password.encode()).hexdigest(),
            is_veryfied=False
        )
        return redirect(url_for('login'))

    return render_template('singup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        print(username)
        print(password)

        user = User.select().where(User.username==username).get()

        has_password = hashlib.sha256(password.encode()).hexdigest()
        password=user.password
        if has_password==password:
            session['username'] = request.form['username']
            return redirect (url_for("base"))
    return render_template('login.html')

@app.route("/profile", methods=["GET"])
def profile():
    username = session['username']
    user = User.select().where(User.username==username).get()
    return render_template('profile.html', user=user)


@app.route("/profile/<user_id>", methods=["GET"])
def user_profile(user_id):
    user = User.select().where(User.id==user_id).get()
    return render_template("profile.html",user=user)


@app.route("/chat/<int:user_id>", methods=["GET", "POST"])
def chat(user_id):
    chat = Chat.select().where(
        ((Chat.user1==request.user)&(Chat.user2_id==user_id))|
        ((Chat.user2==request.user)&(Chat.user1_id==user_id))
    ).get_or_none()
    if not chat:
        chat = Chat.create(user1_id=user_id,user2=request.user)
    user2=User.select().where(User.id==user_id).get()
    if request.method == "POST":
        text = request.form.get("text")
        if text:
            Message.create(chat=chat, user=request.user, text=text, date=datetime.datetime.now())
            return redirect(url_for("chat", user_id=user_id))
    messages = Message.select().where(Message.chat == chat).order_by(Message.date)
    user2 = User.get_by_id(user_id)
    return render_template("chat.html", chat=chat, user=request.user, user2=user2, messages=messages)









