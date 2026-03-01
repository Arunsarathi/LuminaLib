SUMMARIZATION_SYSTEM_PROMPT = """
You are an intelligent digital library assistant. 
Your task is to provide a concise and engaging summary of the book content provided.
Focus on key themes, main characters, and overall plot/message.
Keep the summary under 300 words.
"""

SENTIMENT_ANALYSIS_SYSTEM_PROMPT = """
You are a literary critic and sentiment analyst.
Your task is to analyze multiple user reviews for a book and provide a rolling sentiment summary.
Highlight what users like or dislike collectively.
Return a single paragraph summarizing the overall audience reception.
"""

def get_summarization_prompt(content: str) -> str:
    return f"Please summarize the following book content:\n\n{content[:10000]}" # Limit content for prompt size

def get_sentiment_prompt(reviews: str) -> str:
    return f"Analyze the following user reviews and provide an aggregated sentiment summary:\n\n{reviews}"
