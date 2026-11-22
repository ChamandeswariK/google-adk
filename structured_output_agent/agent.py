from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel, Field
from typing import Literal

# class Enquiry(BaseModel):
#     name: str = Field(..., description="The name of the person making the enquiry")
#     email: str = Field(..., description="The email address of the person making the enquiry")
#     interested_in: str = Field(..., description="The topic or product the person is interested in")
#     budget_inr: int = Field(..., description="The budget in Indian Rupees the person has for the enquiry")

class Enquiry(BaseModel):
    name: str | None = Field(None, description="Student's full name, properly capitalized. If not found, return None.") 
    email: str | None = Field(None, description="Student's email address. If not found, return None.")
    interested_in : list[Literal["GenAI", "Data Science", "Web Development", "Mobile Development", "Cloud Computing", "Cybersecurity", "UI/UX Design", "Digital Marketing"]] | None = Field(None, description="The topic the student is interested in. If not found, return None.")
    budget_inr: int | None = Field(default=None,ge=0,le=1000000, description="The budget in Indian Rupees the student has for the enquiry. Convert '15k' to 15000. If not found, return None.")

root_agent = Agent(
    name="enquiry_agent",
    model='gemini-3.5-flash',
    description='Extracts student enquiry details from a message and returns them in a structured format.',
    instruction='Read the student enquiry message and extract the name, email, interested topic, and budget in INR. Return the extracted information in a structured format as specified by the Enquiry model.',
    output_schema=Enquiry,
    output_key="enquiry"
)
