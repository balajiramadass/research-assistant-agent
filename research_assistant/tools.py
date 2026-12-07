import requests
from bs4 import BeautifulSoup
from ddgs import DDGS

def web_search(query:str)-> str:
  results = DDGS().text(query,max_results=5)
  if not results:
    return "No results found."
  return "\n\n".join(f"{r['title']} \n {r['href']} \n{r['body']}" for r in results)

def fetch_page(url:str)->str:
  resp= requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
  resp.raise_for_status()
  soup= BeautifulSoup(resp.txt,"html.parser")
  for tag in soup(["script","style","nav", "footer"]):
    tag.decompose()
  text =" ".join(soup.get_text(separator=" ").split())
  return text[:3000]

TOOL_FUNCTIONS= {"web_search": web_search,"fetch_page": fetch_page}

TOOL_SCHEMAS =[
  {
    "name": "web_search",
    "description":"Search the web. Returns titles, URLs and snippets for the top results",
    "input_schema":{
      "type":"object",
      "properties": {"query": {"type":"string", "descriptions":"The search suery"}},
      "required":["query"]
    },
  },
  {
    "name":"fetch_page",
    "description":"Download a web page and return its text (first 3000 characters). Use it to read a promising search result in detail", 
    "input_schema":{
      "type":"object",
      "properties": {"url":{"type":"string","description":"Full URL to fetch"}},
      "required":["url"]
    }

  }

]
