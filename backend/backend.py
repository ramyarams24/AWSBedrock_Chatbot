# #Imports
# import boto3
# from langchain_community.chat_models import BedrockChat
# from langchain_core.messages import HumanMessage, SystemMessage
# from langchain.memory import ConversationSummaryBufferMemory
# from langchain.chains import ConversationChain



# #create a function to invoke Model
# def titan_llm():
#     llm=BedrockChat(
#    model_id="amazon.titan-text-express-v1",
#     #model_id="amazon.nova-micro-v1:0",
#     model_kwargs = {
#         "maxTokens":100,   
#         "temperature":0.5,
#         "topP":1
#     }
#     )
#     return llm
# #test
#    # return llm.invoke(input_text)
# #response =titan_llm("What is your name?")
# #print(response)

# #create the memory function for the chatbot

# def create_memory():
#     llm=titan_llm()
#     memory=ConversationSummaryBufferMemory(llm=llm,max_token_limit=256) #Maintain Summary of Previous Messages
#     return memory

# #Create the chat client function to run the chatbot
# def get_chat_response(input_text,memory):
#     llm=titan_llm()
#   #Creating the conversation chain
#     ConversationChainresponse=ConversationChain(llm=llm,memory=memory,verbose=True)
#     chat_response=ConversationChainresponse.invoke(input=input_text)
#     return chat_response['response']
import boto3

bedrock_client = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

def create_memory():
    return []

def get_chat_response(input_text, memory):
    memory.append({
        "role": "user",
        "content": [
            {
                "text": input_text
            }
        ]
    })

    response = bedrock_client.converse(
        modelId="amazon.nova-micro-v1:0",
        messages=memory,
        inferenceConfig={
            "maxTokens": 300,
            "temperature": 0.5,
            "topP": 1
        }
    )

    response_text = response["output"]["message"]["content"][0]["text"]

    memory.append({
        "role": "assistant",
        "content": [
            {
                "text": response_text
            }
        ]
    })

    return response_text
