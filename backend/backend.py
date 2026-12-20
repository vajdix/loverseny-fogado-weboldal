from flask import Flask, jsonify
import db

app = Flask(__name__)

@app.route('/api/posts', methods=['GET'])
def getAllPosts():
    post = db.executeAndFetch("select id, title, body from postok")
    return jsonify(post)

@app.route('/api/posts/<int:id>', methods=['GET'])
def getPostById(id):
    post = db.executeAndFetch("select id, title, body from postok where id="+str(id)+";")
    return jsonify(post)


@app.route('/api/horses', methods=['GET'])
def getAllHorses():
    horse = db.executeAndFetch("select * from lovak")
    return jsonify(horse)

@app.route('/api/horses/<int:id>', methods=['GET'])
def getHorseById(id):
    horse = db.executeAndFetch("select * from lovak where id="+str(id)+";")
    return jsonify(horse)

if __name__ == '__main__':
    app.run(debug=True)