from prompt_template import system_template_text , user_template_text
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_openai import ChatOpenAI
from rednote_model import RedNoteModel
import os

def generate_rednote(subject , api_key , creativity):
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_template_text) ,
        ("user", user_template_text) ,
    ])

    model = ChatOpenAI(model="deepseek-chat",
                       api_key=api_key,
                       base_url="https://api.deepseek.com",
                       temperature=creativity,
                       )

    output_parser = PydanticOutputParser(pydantic_object = RedNoteModel)

    chain = prompt_template | model | output_parser
    result = chain.invoke({
        "subject": subject,
        "parser_instructions": output_parser.get_format_instructions(),
    })

    return result

if __name__ == "__main__":
    print(generate_rednote("大模型" , os.getenv("DEEPSEEK_API_KEY") , 0.5))