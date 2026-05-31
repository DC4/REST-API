#####################  api.py  ##################### 

print("api.py")
# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
print("Start small. Ship something.")

# REST API
print('REST API - https://www.youtube.com/watch?v=z3YMz-Gocmw')

# Creating a virtual environment in the file tray on the left
py -m venv .venv

# Activting the virtual environment to create it
print('This is for Powershell for Gitbash it is a different command')
source .venv/Scripts/activate

print('To deactivate the Virtual environment anytime use the below command - deactivate')
# deactivate

# Install dependencies in the VM
# Installing Flask
pip install flask
# Installing the below to run REST API
pip install flask_restful
# To run SQL we need the below
# ORM - Object Relational Mapping - It is used by Python to communitcate to the DB
pip install flask_sqlalchemy

# To view all of the dependencies we have installed
pip freeze > requirements.txt

# Create a git ignore file - we can have the not needed files stored in here
touch .gitignore

# This is to install all the requirements at once using the requirements.txt from the source code
pip install -r requirements.txt

# Build the API code
print('Createa a new file in the .venv name it as api.py - we can sart coding for the api')

# Step 1,2
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
# Step 3 - After running the create_db.py and creating the database.db
from flask_restful import Resource, Api, reqparse, fields, marshal_with, abort

app = Flask(__name__)
# We do a config - we are naming the sqlite db as 'database.db'
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///database.db'
# Create a DB
db = SQLAlchemy(app)
# Written after Step 3
api = Api(app)

# Before we create DB we need to model our Data so our DB knows the shape of the data that is going to be storing and will be interacting with SQLAlchemy ORM

# We create a class UserModel as we are going to use - User data
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), unique = True, nullable = False)
    email = db.Column(db.String(80), unique = True, nullable = False)
    
    # We are going to need a representation of how to represent the data. This represents the data.
    def __repr__(self):
        return f"User(name = {self.name}, email = {self.name})"

# We use reqparse to define some arguments when they are going to come in when we want to send data to our API - create new users we are going to need to validate that data, if its what we expect
user_args = reqparse.RequestParser()
user_args.add_argument('name', type = 'str', required = True, help = "Name cannot be blank")
user_args.add_argument('email', type = 'str', required = True, help = "Email cannot be blank")

# To fetch GET data we use below JSON format where we have the Key and Data Format
userFields = {
    'id':fields.Integer,
    'name':fields.String,
    'email':fields.String,
    
}

# The @marshal_with decorator is a tool used in Python extension libraries like Flask-RESTful and Flask-RESTX to control, filter, and format the JSON data returned by your API endpoints.

# Using https method GET
class Users(Resource):
    @marshal_with(userFields)
    def get(self):
        # Retrieving all the users from the DB
        users = UserModel.query.all()
        return users
        
    # Now we define the POST method
    @marshal_with(userFields)
    def post(self):
        # to parse the argumets with the definitions we setup earlier
        args = user_args.parse_args()
        user = UserModel(name=args["name"], email=args["email"])
        db.session.add(user)
        db.session.commit()
        users = UserModel.query.all()
        return users, 201
        # Now using POSTMAN or Thunder client we can try to send a GE request using the URL http://localhost:5000/api/users - If you send an empty response you get an empty array and Status : 200 OK. You can try the same with POST using the array like {"name":"Erwin", "email":"Shanna@mellisa.tv"} - the JSON gets created and Status : 201 CREATED. Now we can try to use GET and get all of the user data back. If we POST with no name or mail then we get Status: 400 ERROR as these fields are mandatory

# Logic to write, update / delete just one user
class User(Resource):
    @marshal_with(userFields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        # if user does not exist
        if not user:
            abort(404, "User Not Found")
        return user
    
    # PATCH method    
    @marshal_with(userFields)
    def patch(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        # if user does not exist
        if not user:
            abort(404, "User Not Found")
        user.name = args["name"]
        user.email = args["email"]
        db.session.commit()
        return user
    
    # DELETE method    
    @marshal_with(userFields)
    def delete(self, id):
        # Not needed as no user arguments are to be recieved - args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        # if user does not exist
        if not user:
            abort(404, "User Not Found")
        db.session.delete(user)
        db.session.commit()
        # Send all of the users back same as in above code
        # We send back all of the users from the response and does not contian the deleted ones
        users = UserModel.query.all()
        return users, 204
        

# We can try PATCH and DELETE in the Postman or Thunder client - with url like - http://localhost:5000/api/users/3. Try updating the EMAIL address using PATCH. Then do GET for all users using http://localhost:5000/api/users - Then maybe try DELETE for http://localhost:5000/api/users/1. Then do GET for all users using http://localhost:5000/api/users to see that 1 was deleted.

# Assigning to a URL
api.add_resource(Users, '/api/users/')
# When we give a GET resoource to any .com/api/users we should get all the users returned
# You can now start the api in terminal "py api.py" - ensure the local host number Running on - http://127.0.0.1:5000 - click on the url and you must be able to see the website opened up. Change the url as http://127.0.0.1:5000/api/users - you must be able to see the empty array of users there. But we need user data so we set it up as above in userFields
api.add_resource(User, '/api/users/<int:id>')
# We can test this by going to POSTMAN and giving a GET request - http://localhost:5000/api/users/3 -> This gives user 3.. same way we ca do for 2 & 1


# Scripting for routes to establish connection with the URL
@app.route('/')
def home():
    return '<h1>Flask REST API</h1>'

# We need to run the script
if __name__ == '__main__':
    app.run(debug=True)
    # Debug==True In Python's Flask web framework, the command app.run(debug=True) starts a local development server with active debugging features. Live Reloading: The server automatically restarts whenever you save changes to your Python code. You do not need to manually kill and restart the process. Interactive Debugger: If your application crashes or hits an error, a detailed traceback appears directly in your web browser. It includes an interactive console to inspect variables and execute code right from the error page.The interactive browser debugger allows anyone to execute arbitrary Python code on your hosting server, creating a massive security risk.
    
# to run in terminal give command - py api.py -> This gives the host - like Running on - http://127.0.0.1:5000 -> clicking on this launches the browser and in the browser it displays "Flask REST API" -> This shows our server is up and running.

#####################  create_db.py  ##################### 
print("create_db.py")

from api import app, db

# Creating a DB
with app.app_context():
    db.create_all()

print('we can open a terminal window and in the window type - "py create_db.py - this creates a db and puts it in a folder named instance - inside the newly created instance we see "database.db" file)
