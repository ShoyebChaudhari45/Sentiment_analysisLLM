# E-commerce Review Sentiment Analysis Using LLM

A modular Flask web application for analyzing product reviews using Google's Gemini API.

## Features

- User authentication (login/signup)
- Dashboard for entering product details and reviews
- Sentiment analysis using Gemini API
- History of past analyses
- Responsive UI with Tailwind CSS

## Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Set up environment variables in `.env`:
   - `SECRET_KEY`: Your Flask secret key
   - `MONGO_URI`: MongoDB connection string
   - `GEMINI_API_KEY`: Your Google Gemini API key
6. Ensure MongoDB is running locally or update `MONGO_URI` accordingly
7. Run the application: `python app.py`

## Usage

1. Register a new account or login
2. On the dashboard, enter product name, price, and at least 2 reviews
3. Submit to get sentiment analysis and feedback
4. View past analyses in the History page

## Project Structure

- `app.py`: Main application file
- `models/`: Database models and logic
- `routes/`: Flask blueprints for different pages
- `templates/`: Jinja2 templates
- `static/`: Static files (CSS, JS, images)
