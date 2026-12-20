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


if __name__ == '__main__':
    app.run(debug=True)