from openai import OpenAI
import os
import json
from scraper import fetch_website_contents, fetch_website_links
from summarizer import summarize
from IPython.display import Markdown, display, update_display
from get_link import select_relevant_links

OLLAMA_BASE_URL = 'http://localhost:11434/v1'
MODEL = 'llama3:instruct'
ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')



def fetch_page_and_all_relevant_data(url):
    result = f"\n\n ### Content: {summarize(url)[:100]} \n"
    relevant_links = select_relevant_links(url)
    for link in relevant_links['links']:
        result += f"\n\n ### Links: {link['type']} \n"
        result += summarize(link['url'])[:100]
    print('fetch_page_and_all_relevant_data function ran')
    return result



brochure_system_prompt = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information.
"""


def get_brochure_user_prompt(company_name, url):
    user_prompt = f"""
    You are looking at a company called: {company_name}
    Here are the contents of its landing page and other relevant pages;
    use this information to build a short brochure of the company in markdown without code blocks.\n\n
    """
    user_prompt += fetch_page_and_all_relevant_data(url)
    return user_prompt

def create_brochure(company_name, url):
    response = ollama.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": brochure_system_prompt},
            {"role": "user", "content": get_brochure_user_prompt(company_name, url)}
        ],
    )
    result = response.choices[0].message.content
    return result
    #display(Markdown(result))
    
    
print(create_brochure('Hugging face', 'https://huggingface.co/'))