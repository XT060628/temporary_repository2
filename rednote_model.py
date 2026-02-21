from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import List

class RedNoteModel(BaseModel):
    title : List[str] = Field(description = "小红书的五个标题" , max_length = 5 , min_length = 5)
    content : str = Field(description = "小红书的正文内容")