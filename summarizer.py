from openai import OpenAI
from scraper import fetch_website_contents

OLLAMA_BASE_URL = 'http://localhost:11434/v1'
MODEL = 'llama3'

system_prompt = """
You are helpfull assistant. Provide a short summary of scrapped 
content. Do not wrap the markdown in a code bloack - respond just with the markdown
"""

user_prompt = """
Here are the content of website.
Provide a short summary of this website {website}.
"""

def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt.format(website = website)}
    ]
  

def summarize(url):
    ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')
    website = fetch_website_contents(url)
    response = ollama.chat.completions.create(
        model = MODEL,
        messages=messages_for(website)
    )  
    return response.choices[0].message.content


def main():
    url = input("Enter a url to summarize")
    print("\nFetching and summarizing..\n")
    summary = summarize(url)
    print(summary)
    
    
if  __name__ == "__main__":
    main()