from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings

embeddings=OpenAIEmbeddings(
    model='text-embedding-3-small',
    dimensions=64
)

vector=embeddings.embed_query("This is embedding example")

print(vector)

#this will not work, openAI emb are paid...