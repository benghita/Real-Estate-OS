# Configuration for Real Estate OS
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_gemini_api_key():
    """
    Get the Gemini API key from environment variables.
    Tries multiple possible environment variable names.
    """
    # Try different possible environment variable names
    api_key = (
        os.getenv('GOOGLE_API_KEY') or
        os.getenv('GEMINI_API_KEY') or
        os.getenv('GOOGLE_AI_API_KEY') or
        os.getenv('GEMINI_GOOGLE_API_KEY')
    )
    
    if not api_key:
        raise ValueError(
            "Gemini API key not found. Please set one of the following environment variables:\n"
            "- GOOGLE_API_KEY\n"
            "- GEMINI_API_KEY\n"
            "- GOOGLE_AI_API_KEY\n"
            "- GEMINI_GOOGLE_API_KEY\n\n"
            "You can set it in a .env file or as an environment variable."
        )
    
    return api_key

def setup_gemini_environment():
    """
    Set up the Gemini environment with the API key.
    This should be called before creating any agents.
    """
    api_key = get_gemini_api_key()
    os.environ['GOOGLE_API_KEY'] = api_key
    return api_key
