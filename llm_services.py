import os
import logging
from dotenv import load_dotenv
from logging_config import setup_logging
from langchain_groq import ChatGroq

load_dotenv()
setup_logging()
logger = logging.getLogger("llm_serivce")
model = ChatGroq(
        temperature=0.0,
        model_name="llama-3.3-70b-versatile", # or use : llama-3.1-8b-instant
        api_key=os.getenv("GROQ_API_KEY", None)
    )

def generate_response_for_automation_result(prompt: str) -> str:
    messages = [
    (
        "system",
        "You are a helpful assistant and your task is to proceed with human instructions.",
    ),
    ("human", f"{prompt}")]
    logger.debug(f"LLM request messages: {messages}")
    llm_response = model.invoke(messages)
    logger.info(f"LLM response received: {llm_response}")
    return llm_response

def hallucination_checker(prompt:str) -> str:
    messages = [
    (
        "system",
        "You are a helpful assistant and your task is to check whether the provided information is hallucinated or not. If the information is hallucinated, respond with 'True', otherwise respond with 'False'.",
    ),
    ("human", f"{prompt}")]
    logger.debug(f"LLM request messages: {messages}")
    llm_response = model.invoke(messages)
    logger.info(f"LLM response received: {llm_response}")
    return llm_response

def llm_to_process_valid_user_query(prompt: str) -> str:
    messages = [
    (
        "system",
        "You are a helpful assistant and your task is to proceed with human instructions.",
    ),
    ("human", f"Your task is to verify that provided query is semantically belongs to ITSM incident management domain. If it belongs to ITSM incident management domain, respond with 'proceed', otherwise respond with 'invalid query'. Here is the user query: {prompt}")]
    logger.debug(f"LLM request messages: {messages}")
    llm_response = model.invoke(messages)
    logger.info(f"LLM response received: {llm_response}")
    return llm_response