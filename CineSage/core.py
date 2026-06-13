from dotenv import load_dotenv
from typing import List, Optional

from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

load_dotenv()

# Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0
)

# Schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str

# Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
Extract movie information from the paragraph.

{format_instructions}

If some information is missing, return null.
"""
    ),
    ("human", "{paragraph}")
])

# Input
para = input("Give your paragraph: ")

# Final prompt
final_prompt = prompt.invoke({
    "paragraph": para,
    "format_instructions": parser.get_format_instructions()
})

# Model response
response = model.invoke(final_prompt)

print("\nRaw Response:\n")
print(response.content)

# Parsing
movie_data = parser.parse(response.content)

print("\nParsed Output:\n")
print(movie_data)