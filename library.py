from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio
import rich

class LibraryBook (BaseModel):
    book_id :  str | int
    book_title : str
    author_name : str
    is_available :bool 
    
library_book=LibraryBook(  book_id ="Book-123", book_title = "Python Programming", author_name = "John Carter",  is_available = True  )    

@function_tool
def get_library_book(wrapper: RunContextWrapper[LibraryBook]):
    # rich.print(wrapper.context.student_name)
    return f'The customer account detail is{wrapper.context}'

library_agent = Agent(
    name="Library Agent",
    instructions="You are a helpful assistant, always call the tool to get the Library book information. ",
    tools=[get_library_book]
)

async def main():
    result = await Runner.run(
        library_agent,"what is the book details. ",
        run_config=config,
        context=library_book,
        )
    rich.print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())