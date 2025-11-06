# E-commerce Review Sentiment Analysis Using LLM

## Introduction

This is a modular Flask web application designed for analyzing product reviews from e-commerce platforms. It leverages Google's Gemini API (via LangChain) to perform sentiment analysis on user-submitted reviews, providing insights into whether a product is worth buying based on its price and customer feedback. The application includes user authentication, a user-friendly dashboard, and a history feature to track past analyses.

## Tech Stack

- **Backend Framework**: Flask (Python web framework)
- **Database**: MongoDB (NoSQL database for storing users and analyses)
- **AI/ML**: Google Generative AI (Gemini API) integrated with LangChain for structured sentiment analysis
- **Frontend**: Jinja2 templates with Tailwind CSS for responsive UI
- **Authentication**: Flask sessions for user management
- **Environment Management**: python-dotenv for handling environment variables
- **Other Libraries**:
  - Pydantic for data validation and structured output parsing
  - PyMongo for MongoDB interactions
  - Werkzeug for Flask utilities

## How It Works

1. **User Registration/Login**: Users create accounts or log in using email and password. Credentials are stored securely in MongoDB.

2. **Dashboard Input**: Authenticated users enter product details (name, price) and at least 2 reviews on the dashboard.

3. **Sentiment Analysis**:
   - The app sends the product information and reviews to Google's Gemini API via LangChain.
   - A structured prompt instructs the AI to analyze sentiment (Positive, Negative, or Neutral) and provide concise feedback on whether the product is worth buying, considering price and reviews.
   - The AI response is parsed using Pydantic for consistent output format.

4. **Results Display**: The dashboard shows the analysis results, including overall sentiment and buying recommendation.

5. **Data Persistence**: Each analysis is saved to MongoDB linked to the user's account.

6. **History View**: Users can view all their past analyses on a dedicated history page.

## Features

- **User Authentication**: Secure login and signup system
- **Sentiment Analysis**: AI-powered analysis of product reviews
- **Dashboard**: Intuitive interface for inputting product details and reviews
- **History Tracking**: View past analyses
- **Responsive Design**: Mobile-friendly UI using Tailwind CSS
- **Modular Architecture**: Organized code structure with blueprints for different routes
- **Environment Configuration**: Secure handling of API keys and database URIs

## Conclusion

This sentiment analysis application demonstrates the integration of modern web technologies with AI capabilities. It provides a practical tool for consumers to make informed purchasing decisions based on aggregated review sentiments. The modular design makes it easy to extend with additional features like batch analysis, advanced filtering, or integration with e-commerce APIs.

The project showcases best practices in Flask development, secure API usage, and structured AI output parsing, making it a solid foundation for further enhancements in the field of AI-powered consumer analytics.
