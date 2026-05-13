# app.py

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Array used as database
list_members = [

    {
        "name": "Jordan Lee",
        "age": 17,
        "membership": "Student"
    },

    {
        "name": "Mia Thompson",
        "age": 18,
        "membership": "Student"
    },

    {
        "name": "Gorgina Mitchell",
        "age": 35,
        "membership": "Teacher"
    }

]


# Home Page
@app.route('/')
def index():
    return render_template('index.html')


# Show All Members
@app.route("/members")
def members():
    return render_template('members.html', members=list_members)


# Add Member Page
@app.route('/add', methods=['GET', 'POST'])
def add_member():

    if request.method == 'POST':

        # Get form data

        # Create dictionary
        member = {
            "name": request.form["name"],
            "age": request.form["age"],
            "membership": request.form["membership"]
        }

        # Add to array
        list_members.append(member)
        #important to note that 'url_for() is used insted of render_template() to prevent unwanted resubmissions
        return redirect('/members')

    return render_template('add_member.html')


# Delete Member Page
@app.route('/delete', methods=['GET', 'POST'])
def delete_member():

    if request.method == 'POST':

        index = int(request.form['index'])

        # Remove member
        if 0 <= index < len(list_members):
            list_members.pop(index)

        return redirect('/members')

    return render_template('delete_member.html', members=list_members)


# Run Flask App
if __name__ == '__main__':
    app.run(debug=True)