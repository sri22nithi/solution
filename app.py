from flask import Flask, request, jsonify
from model import generate_roadmap

app = Flask(__name__)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    
    skills = data.get("skills", [])
    interests = data.get("interests", [])
    goals = data.get("goals", "")
    
    roadmap = generate_roadmap(skills, interests, goals)
    
    return jsonify(roadmap)

if __name__ == '__main__':
    app.run(debug=True)