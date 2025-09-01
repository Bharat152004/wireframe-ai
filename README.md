# AI Wireframe Generator

A GenAI-powered wireframe generator that creates HTML/CSS wireframes from text descriptions using Google's Gemini API.

## Features

- 🎨 **AI-Powered Generation**: Uses Google Gemini to generate wireframes from natural language descriptions
- 🖥️ **Real-time Preview**: Instantly preview generated wireframes in the browser
- 📱 **Responsive Design**: Generated wireframes are mobile-friendly and responsive
- 💾 **Download Feature**: Download generated HTML files for use in your projects
- 🚀 **Modern UI**: Clean, professional interface with gradient backgrounds
- ⚡ **Fast & Efficient**: Quick generation with real-time feedback

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- A Google AI Studio API key (Gemini API)

### 2. Installation

1. Clone or navigate to the project directory:
   ```bash
   cd c:\wirefram-ai
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   - Copy `.env.example` to `.env`
   - Get your Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Add your API key to the `.env` file:
     ```
     GEMINI_API_KEY=your_actual_api_key_here
     ```

### 3. Running the Application

Start the Flask backend server:
```bash
python app.py
```

The application will be available at:
- **Local**: http://localhost:5000
- **Network**: http://0.0.0.0:5000

## How to Use

1. **Open the Application**: Navigate to http://localhost:5000 in your browser
2. **Enter Description**: Type a description of the wireframe you want to create
3. **Generate**: Click "Generate Wireframe" to create your wireframe
4. **Preview**: View the generated wireframe in real-time
5. **Download**: Save the HTML file to use in your projects

## Example Prompts

Try these example prompts to get started:

- "A modern landing page for a SaaS product with hero section, pricing table, and testimonials"
- "E-commerce product listing page with filters, product grid, and pagination"
- "Social media dashboard with post feed, trending topics sidebar, and user profile section"
- "Restaurant website with menu cards, image gallery, and reservation form"

## API Endpoints

- `GET /` - Main application interface
- `POST /generate-wireframe` - Generate wireframe from prompt
- `GET /health` - Check API configuration status

## Project Structure

```
wirefram-ai/
├── app.py              # Flask backend application
├── templates/
│   └── index.html      # Frontend interface
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
└── README.md          # This file
```

## Technology Stack

- **Backend**: Python Flask, Google Generative AI
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **AI Model**: Google Gemini 1.5 Flash
- **Styling**: Modern CSS with gradients and animations

## Troubleshooting

### API Key Issues
- Ensure your `.env` file contains a valid Gemini API key
- Check that the API key has proper permissions
- Visit the health endpoint to verify configuration

### Connection Issues
- Make sure Flask is running on the correct port (5000)
- Check firewall settings if accessing from other devices
- Verify all dependencies are installed correctly

## Contributing

Feel free to fork this project and submit pull requests for improvements!

## License

This project is open source and available under the MIT License.
