from flask import Flask,redirect,url_for
app=Flask(__name__)
@app.route('/')
def index():
    return "Hello World"
@app.route('/home')
def home():
    return "i am in home page"
@app.route("/second")
def second():
    return "i am in second page"
@app.route("/marks/<int:marks>")
def marks(marks):
    print(type(marks))
    if marks>35:
        #return redirect("http://127.0.0.1:5000/home")
        return redirect(url_for("home"))
    else:
        #return redirect("http://127.0.0.1:5000/second")
        return redirect(url_for("second"))
    #return "marks"
app.run(use_reloader=True)
