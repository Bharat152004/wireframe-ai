from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai  # type: ignore
import os
from dotenv import load_dotenv
import json
from typing import Optional

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Gemini API
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
model: Optional[object] = None
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)  # type: ignore
        model = genai.GenerativeModel('gemini-1.5-flash')  # type: ignore
    except Exception as e:
        print(f"Error configuring Gemini API: {e}")
        model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-wireframe', methods=['POST'])
def generate_wireframe():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
            
        prompt = data.get('prompt', '') if data else ''
        
        if not prompt:
            return jsonify({'error': 'Prompt is required'}), 400
        
        if not GEMINI_API_KEY or model is None:
            return jsonify({'error': 'Gemini API key not configured or model initialization failed'}), 500
        
        # Enhanced prompt for better wireframe generation
        enhanced_prompt = f"""
        Create a complete HTML wireframe with CSS styling for: {prompt}

        Requirements:
        1. Generate clean, semantic HTML structure
        2. Include inline CSS styles for a polished look
        3. Use modern CSS features like flexbox or grid
        4. Make it responsive and mobile-friendly
        5. Use appropriate colors, typography, and spacing
        6. Include placeholder content that makes sense for the wireframe
        7. No external dependencies - everything should be self-contained
        
        Please provide only the complete HTML code with embedded CSS, ready to be displayed in a browser.
        Make it look professional and modern.
        
        Description: {prompt}
        """
        
        # Generate content using Gemini
        response = model.generate_content(enhanced_prompt)  # type: ignore
        generated_html = response.text
        
        # Clean up the response to extract HTML
        if "```html" in generated_html:
            # Extract HTML from markdown code blocks
            start = generated_html.find("```html") + 7
            end = generated_html.find("```", start)
            if end != -1:
                generated_html = generated_html[start:end].strip()
        elif "```" in generated_html:
            # Handle generic code blocks
            start = generated_html.find("```") + 3
            end = generated_html.rfind("```")
            if end != -1 and end > start:
                generated_html = generated_html[start:end].strip()
        
        return jsonify({
            'success': True,
            'html': generated_html,
            'prompt': prompt
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'api_configured': bool(GEMINI_API_KEY)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
