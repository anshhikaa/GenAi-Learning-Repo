# Learning repository for Generative Ai
## Topics :
#### 1. Langchain :


  Day 1 : made the project structure using uv package installer , got the api key from groq , gemini , openai for further use


  Day 2 : initialized llm model using init_chat_model function in the model chat_model , learnt about langchain_core module


  Day 3 : Part1) Tried to use dynamic prompt template , understood the difference between a static SystemMessage and dynamic prompt(flexible blueprint) 
  
  i) Inject the values of placeholders at runtime. The system message is created behind the scenes at runtime 
  
  ii) The systemMessage is reattached automaically by langchain to the LLM at every .invoke() or .stream(), instead of manually added it everytime in case of static SystemMessage.

  Part2) Built chain using LCEL 

  i) Simple sequential chaining to generate story (prompt|llm|parser)

  ii) State preserving chain where story is generated then stored in a dict using RunnablePassThrough before passing it onto analysis prompt , then storing the analysis as well , printing both story and analysis in a single .invoke().

  iii) why state preserving ? The story if not stored would be lost once the analysis prompt gets executed 

  Day4) Built a simple QnA chatbot using Langchain and strealit 


  Day 5) Integrated tool with LLM


  i) Creating custom tool :


  1) using tool decorator


  2) using StructuredTool


  2) Using inbuilt Tool from langchain_community


  ii) binding with LLM using .bind_tools([tools])


  iii) Use a loop to execute the tool requested by the LLM

  Day6) Understood the theory of RAG and LangGraph


  i) basic coding structure of langGraph (node, states, connecting them, compiling the builder, invoking the graph)


  ii) Theory of RAG
     

     a) Need : An LLM can only answer from the data it has been trained upon , to give answers about current affairs , or about an organisation's internal working it would require content(external information)


     b) the context is provided by RAG (extract the external data->chunks->embeddings->vector space)


     c) the semantic search is done in the vector space with the query and grabs the closest cluster of chunk near the query and returns the context to the llm 