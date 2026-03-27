from flask import Flask, request, jsonify

#Create the flask applicationn instance
app = Flask(__name__)


# This will act as our data base. Array - Temporary in memory 
notes = []

# This is the home route
@app.route('/health')
def home():
    return {"status": "healthy"}

# We are building a GET Method
@app.route('/notes', methods=['GET'])
def get_notes():
    #jsonify converts Python list/dict into JSON response
    return jsonify(notes)

# We are building a POST Method
# POST endpoint to add a new note
# Example: POST /notes with JSON body
@app.route('/notes', methods=['POST'])
def add_notes():
    # request.json gets the JSON data sent by the client
    data = request.json

    # Add the new note to our list
    notes.append(data)

    # Return a success message and HTTP status code 201 (created)
    return {"message": "Note added"}, 201

# DELETE endpoint to remove a note by index
# Example: DELETE /notes/0
@app.route('/notes/<int:index>', methods=['DELETE'])
def delete_note(index):

    if index < len(notes): #check if the index exists in the list

        notes.pop(index)    #Remove the note at the index
        return{"message": "Note deleted"}
    
    return {"error": "Not Found"}, 404 #If index doesnt exist return error

# This runs the app when you execute the file directly,
# host='0.0.0.0' makes it accessible from outside the container
# port=5000 is where the app runs.
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)