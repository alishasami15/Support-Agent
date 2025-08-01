import os
from dotenv import load_dotenv
from context import SupportContext
from support.triage_agent import triage_agent
from guardrails import output_guardrail
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def collect_user_input():
    name = input(" Enter your name: ")
    premium = input(" Are you a premium user? (y/n): ").lower() == "y"
    issue_type = input(" Issue type (billing/technical/general): ").lower()
    message = input(" Describe your issue: ")
    return SupportContext(
        user_name=name,
        is_premium_user=premium,
        issue_type=issue_type,
        input=message
    )

if __name__ == "__main__":
    print("===  Support Agent System ===\n")
    context = collect_user_input()
    result = triage_agent(context)
    print("\n Response:\n")
    print(output_guardrail(str(result)))
