from flask import Flask, url_for, render_template

app = Flask(__name__)

def header():
        return render_template("index.html", )
        
@app.route("/")
def home():
    page_title ="My Page"
    nav_list = ["Home", "Courses", "Contact", "Login/Signup"]
    return render_template("index.html", title=page_title, nav_list=nav_list)
    
    
if __name__ == "__main__":
    app.run()