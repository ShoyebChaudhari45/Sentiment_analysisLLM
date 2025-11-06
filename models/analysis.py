from models.database import analyses_collection
from bson.objectid import ObjectId
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()


# ✅ Define structured output using Pydantic
class SentimentAnalysisOutput(BaseModel):
    sentiment: str = Field(description="Overall sentiment of the product (Positive, Negative, or Neutral).")
    feedback: str = Field(description="Short feedback on whether to buy the product or not considering its price and reviews.")


# ✅ Define LangChain model and parser
parser = PydanticOutputParser(pydantic_object=SentimentAnalysisOutput)
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash-exp", api_key=os.getenv("GEMINI_API_KEY"))


class Analysis:
    def __init__(self, user_id, product_name, product_price, reviews, sentiment, feedback):
        self.user_id = user_id
        self.product_name = product_name
        self.product_price = product_price
        self.reviews = reviews
        self.sentiment = sentiment
        self.feedback = feedback

    @staticmethod
    def analyze_sentiment(product_name, product_price, reviews):
        # ✅ Build structured prompt
        prompt_template = ChatPromptTemplate.from_template("""
        You are an expert product review analyzer.
        Analyze the sentiment of the following product reviews for "{product_name}" priced at ₹{product_price}.
        Give a short and concise feedback on whether the product is worth buying or not, based on the price and reviews.

        Reviews:
        {reviews}

        {format_instructions}
        """)

        # ✅ Prepare prompt with format instructions
        formatted_prompt = prompt_template.format_messages(
            product_name=product_name,
            product_price=product_price,
            reviews="\n".join(reviews),
            format_instructions=parser.get_format_instructions()
        )

        # ✅ Generate structured output
        response = model.invoke(formatted_prompt)
        parsed_output = parser.parse(response.content)

        return parsed_output.sentiment, parsed_output.feedback

    @staticmethod
    def save_analysis(user_id, product_name, product_price, reviews):
        sentiment, feedback = Analysis.analyze_sentiment(product_name, product_price, reviews)
        analysis_data = {
            'user_id': user_id,
            'product_name': product_name,
            'product_price': product_price,
            'reviews': reviews,
            'sentiment': sentiment,
            'feedback': feedback
        }
        result = analyses_collection.insert_one(analysis_data)
        return str(result.inserted_id)

    @staticmethod
    def get_user_analyses(user_id):
        return list(analyses_collection.find({'user_id': user_id}))
