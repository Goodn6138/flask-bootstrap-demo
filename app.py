from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

@app.route('/')
def index():
    # Provided code snippet integrated here
    print("Hello from Flask backend!")
    return send_from_directory('', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    # Simple placeholder logic – just echo the received input
    input_val = data.get('input', '')
    message = f"Received input: {input_val}"
    return jsonify({"message": message})

if __name__ == '__main__':
    app.run(debug=True)