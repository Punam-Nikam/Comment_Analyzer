import google.generativeai as genai
from django.shortcuts import render

# Configure your API key directly
genai.configure(api_key="Your_GEMINI_API_key")  # #<--Replace with your real API key

def index(request):
    if request.method == 'POST':
        # Get the input value from the form
        creation_input = request.POST.get('creationInput')

        # Define generation configuration
        generation_config = {
            "temperature": 1,
            "top_p": 0.95,
            "top_k": 64,
            "max_output_tokens": 8192,
            "response_mime_type": "text/plain",
        }

        # Initialize the model WITHOUT custom safety settings
        model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config,
)
        
        
        # Define the prompt for sentiment analysis
        prompt = f"""The following data contains user comments: {creation_input}. 
Please analyze the sentiment of these comments:
1) Provide a general count of positive comments.
2) Provide a general count of negative comments.
3) Provide a general count of neutral comments.
4) If possible, highlight any suggestions or recommendations in one line.
5) Provide the total count of comments in the next line.
IMPORTANT: Do not include extra text, stars, or symbols. 
Just give the requested info as count only,do not show in worlds like general count of positive comments are :count like this,only advice need words."""

        # Start chat session and get response
        chat_session = model.start_chat(history=[])
        response = chat_session.send_message(prompt)
        response = response.text
        lines = response.splitlines()

        # Extract the desired variables with fallback
        positive_comments = lines[0] if len(lines) > 0 else "0"
        negative_comments = lines[1] if len(lines) > 1 else "0"
        neutral_comments = lines[2] if len(lines) > 2 else "0"
        advice = lines[3] if len(lines) > 3 else "No advice"
        total = lines[4] if len(lines) > 4 else "0"

        return render(request, 'app/home.html', {
            'positive_comments': positive_comments,
            'negative_comments': negative_comments,
            'neutral_comments': neutral_comments,
            'total': total,
            'advice': advice
        })
    
    # If GET request, just render the form
    return render(request, 'app/home.html')
