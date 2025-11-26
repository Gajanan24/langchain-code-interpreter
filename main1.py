from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_experimental.tools import PythonREPLTool
from langchain.agents import create_agent 
from langchain_core.messages import HumanMessage

load_dotenv()

def main():
    print("Start")

    instructions = """You are an agent designed to write and execute Python code to answer user questions.
    You have access to a Python REPL, which you can use to execute python code.
    If you get an error when executing code, debug your code and try again.
    Only use the output OF your code to answer the question.
    You might know the answer without executing code, but you should still run the code to get the answer.
    If it does not seem like you can write code to answer the question, just return "I don't know" as the answer.
    """

    tools = [PythonREPLTool()]
    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")


    agent_executor = create_agent(
        model=llm, 
        tools=tools, 
        system_prompt=instructions 
    )

    query = "generate and save in current working directory QRcodes that point https://github.com/Gajanan24 you have qrcode package installed already"
    
    print("Invoking agent...")
    
   
    response = agent_executor.invoke(
        {"messages": [HumanMessage(content=query)]}
    )

    # Print the final response (the last message from the AI)
    print(response["messages"][-1].content)

if __name__ == "__main__":
    main()