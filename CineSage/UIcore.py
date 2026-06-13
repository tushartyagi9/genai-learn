import streamlit as st
from dotenv import load_dotenv
from typing import List, Optional

from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# Load environment variables
load_dotenv()

# Streamlit UI
st.title("🎬 CineSage")
st.write("Extract movie information from a paragraph")

# Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0
)

# Schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: Optional[List[str]] = None
    director: Optional[str] = None
    cast: Optional[List[str]] = None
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

# Text input
para = st.text_area("Enter movie paragraph")

# Button
if st.button("Extract Information"):

    if para.strip() == "":
        st.warning("Please enter a paragraph.")
    else:
        try:
            # Final prompt
            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instructions": parser.get_format_instructions()
            })

            # Model response
            response = model.invoke(final_prompt)

            # Raw Response
            st.subheader("Raw Response")
            st.code(response.content, language="json")

            # Parsed Output
            movie_data = parser.parse(response.content)

            st.subheader("Parsed Output")
            st.write(movie_data)

        except Exception as e:
            st.error(f"Error: {e}")
