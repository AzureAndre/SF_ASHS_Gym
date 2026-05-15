# app.py

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///gym.db"
db=SQLAlchemy(app)

class Members(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    membership = db.Column(db.String(20), nullable=False)   

# Array used as database

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Show All Members
@app.route("/members")
def members():
    db_members = Members.query.all()
    return render_template('members.html', members=db_members)


# Add Member Page
@app.route('/add', methods=['GET', 'POST'])
def add_member():

    if request.method == 'POST':

        # Get form data
        new_member = Members(name=request.form["name"], 
                            age=request.form["age"],
                            membership=request.form["membership"])
        db.session.add(new_member)
        db.session.commit()
        
                # Create dictionary
        member = {
            "name": request.form["name"],
            "age": request.form["age"],
            "membership": request.form["membership"]
        }

        # Add to array

        #list_members.append(member)
        #important to note that 'url_for() is used insted of render_template() to prevent unwanted resubmissions
        return redirect('/members')

    return render_template('add_member.html')


# Delete Member Page
@app.route('/delete', methods=['GET', 'POST'])
def delete_member():
    db_members = Members.query.all()
    if request.method == 'POST':
        id = int(request.form['id'])
        member_to_delete = Members.query.get(id)
        if member_to_delete:
            db.session.delete(member_to_delete)
            db.session.commit()
        return redirect('/members')

    return render_template('delete_member.html', members=db_members)


# Run Flask App
if __name__ == '__main__':
    app.run(debug=True)