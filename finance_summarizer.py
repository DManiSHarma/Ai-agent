# --- STEP 1: Import the libraries we installed ---
import requests                     # To talk to the NewsAPI
from newspaper import Article       # To extract text from news websites
from sumy.parsers.plaintext import PlaintextParser # To prepare text for summarization
from sumy.nlp.tokenizers import Tokenizer          # To break text into sentences
from sumy.summarizers.lsa import LsaSummarizer     # The actual math that does the summarizing

# --- STEP 2: Set up your configuration ---
# Replace this string with your actual key from NewsAPI.org
API_KEY = 'ea2b47f314fe473e8408cebfea881112' 

# This is the exact URL to ask NewsAPI for top US business headlines
NEWS_URL = f"https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey={API_KEY}"

def main():
    print("Fetching the latest financial news...\n")
    
    # --- STEP 3: Ask NewsAPI for the headlines ---
    # We use 'requests.get' to visit the URL, and '.json()' to convert the response into a Python dictionary
    response = requests.get(NEWS_URL).json()
    
    # Check if the API request was successful
    if response.get('status') != 'ok':
        print("Error fetching news. Please check your API key.")
        return

    # Extract the list of articles from the response (we will just take the top 3)
    articles = response['articles'][:3]
    
    # --- STEP 4: Loop through each article ---
    for i, item in enumerate(articles, start=1):
        title = item['title']
        source_url = item['url']
        
        print(f"--- Article {i} ---")
        print(f"Headline: {title}")
        
        # --- STEP 5: Safe Execution (Error Handling) ---
        # We use a try-except block. If a website blocks our scraper, it won't crash the whole program.
        try:
            # Create a newspaper3k Article object and tell it the URL
            article = Article(source_url)
            
            # Download the webpage and extract the text
            article.download()
            article.parse()
            
            # Save the raw text we extracted
            raw_text = article.text
            
            # If the text is too short, we skip summarization
            if len(raw_text) < 100:
                print("Summary: (Article text too short or blocked by website)")
            else:
                # --- STEP 6: Summarize the text ---
                # Prepare the text for sumy using the English language
                parser = PlaintextParser.from_string(raw_text, Tokenizer("english"))
                summarizer = LsaSummarizer()
                
                # Ask sumy to give us a 3-sentence summary
                summary_sentences = summarizer(parser.document, 3)
                
                # Combine the summary sentences into one paragraph and print it
                print("Summary:")
                for sentence in summary_sentences:
                    print(f"- {sentence}")
                    
        except Exception as e:
            # If anything goes wrong (e.g., a broken link), print an error and move to the next article
            print(f"Summary: (Could not process this article. Error: {e})")
            
        # --- STEP 7: Source Attribution ---
        print(f"Source URL: {source_url}\n")

# This tells Python to run the 'main()' function when we execute the script
if __name__ == "__main__":
    main()