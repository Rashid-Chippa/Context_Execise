from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio
import rich


class StudentProfile (BaseModel):
    student_id :  str
    student_name : str
    current_semester : int
    total_courses : int

student=StudentProfile(
    student_id = "stu-456",
    student_name = "Hassan Ahmed",
    current_semester = 4,
    total_courses = 5
)    
    
@function_tool
def get_student_profile(wrapper: RunContextWrapper[StudentProfile]):
    return f'The Student Profile is{wrapper.context}'

student_agent = Agent(
    name="Student Agent",
    instructions="You are a helpful assistant, always call the tool to get the student information. You can get the student profile by calling the tool.",
    tools=[get_student_profile],
    
)
async def main():
    result = await Runner.run(student_agent,"what is the student id. ",
        run_config=config,
        context=student,
    )
    rich.print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())    
    
    