# AI-Tech-Blog-Research-Agent
Its a AI tech blog agent which is created to gather all the tech related blogs information with a single prompt to the agent.The information is gathered from all the top tech blog pages and the latest information is given to us.


Architecture Design:



                     ┌──────────────────┐
                     │      USER        │
                     │                  │
                     │ "Latest AI blogs"│
                     └────────┬─────────┘
                              │
                              ↓
             

                    ┌──────────────────┐
                    │    OCI AI Agent  │
                    │                  │
                    │ Understand query │
                    └────────┬─────────┘
                             │
               ┌─────────────┼─────────────┐
               ↓             ↓             ↓
        ┌────────────┐ ┌────────────┐ ┌────────────┐
        │   Google   │ │ Cloudflare │ │  Netflix   │
        │ Blog Tool  │ │ Blog Tool  │ │ Blog Tool  │
        └─────┬──────┘ └─────┬──────┘ └─────┬──────┘
              │              │              │
              └──────────────┼──────────────┘
                             ↓
                    ┌──────────────────┐
                    │ Article Filtering│
                    │                  │
                    │ AI / ML / Cloud  │
                    └────────┬─────────┘
                             ↓
                    ┌──────────────────┐
                    │ Article Content  │
                    │ Retrieval        │
                    └────────┬─────────┘
                             ↓
                    ┌──────────────────┐
                    │ OCI Generative AI│
                    │      Model       │
                    └────────┬─────────┘
                             ↓
                    ┌──────────────────┐
                    │ Consolidated     │
                    │ Knowledge        │
                    └────────┬─────────┘
                             ↓
                    ┌──────────────────┐
                    │ Web Application  │
                    └──────────────────┘

=======================================================================================================================================
Working of Agent:

Task 1: It should understand the user's request correctly.

Ex: Give me today's AI blogs: 
    topic: AI
    date= today
    sources= all
    date_range= if requested between some date range

Task 2: Call correct tools:

	get_google_blogs()
	get_netflix_blogs()
	get_netflix_blogs()

Task 3: As these blogs will have many information on different topics like data science, AI and others, Agent needs to filter the articles.
	
	the filtered articles needs to be sent to LLM based on the users request.

Task 4: Read and summarize the articles. 

Task 5:Consolidate the information.

Task 6: Implementing RAG: Instead of asking LLM to read the entire info on the internet, We can use RAG for the data(optional)

Task 7: Implementing MCP server(Integrating every source as a function)
 
