from flask import Flask, render_template, request, jsonify, session, send_from_directory
import json
import os
from src.openrouter_chat import load_jokes_dataset, create_grounding_context, chat_with_openrouter

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-this'  # Change this to a random secret key

# Load jokes once at startup
jokes = load_jokes_dataset()
grounding_context = create_grounding_context(jokes)

@app.route('/images/<path:filename>')
def serve_images(filename):
    return send_from_directory(os.getcwd(), filename)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Initialize conversation history in session
    if 'conversation_history' not in session:
        session['conversation_history'] = []
    
    try:
        result = chat_with_openrouter(user_message, grounding_context, session['conversation_history'])
        assistant_reply = result["choices"][0]["message"]["content"]
        
        # Update conversation history
        session['conversation_history'].append({"role": "user", "content": user_message})
        session['conversation_history'].append({"role": "assistant", "content": assistant_reply})
        session.modified = True
        
        return jsonify({'response': assistant_reply})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/clear', methods=['POST'])
def clear_history():
    session['conversation_history'] = []
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
