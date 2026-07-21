from metrics import RAGTraced
from starter import index
from starter import client
query = "How does the agentic loop keep calling the model until it stops?"
RGTraced= RAGTraced( index,client)
answer = RGTraced.rag(query)


count= RAGTraced.count
print(answer)