from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio
import rich

class BankAccount (BaseModel):
    account_number :  str | int
    Customer_name : str
    account_balance : float
    account_type : str
    
bank_account=BankAccount( account_number ="acc-7", Customer_name= "Fatima Khan", account_balance = 755700.50, account_type = "Savings")    

@function_tool
def get_bank_account(wrapper: RunContextWrapper[BankAccount]):
    # rich.print(wrapper.context.student_name)
    return f'The customer account detail is{wrapper.context}'

bank_agent = Agent(
    name="Bank Agent",
    instructions="You are a helpful assistant, always call the tool to get the Account information. ",
    tools=[get_bank_account]
)

async def main():
    result = await Runner.run(
        bank_agent,"what is the customer details. ",
        run_config=config,
        context=bank_account,
        )
    rich.print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())