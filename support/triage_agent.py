from support.billing_agent import billing_agent
from support.tech_agent import tech_agent

def triage_agent(context):
    if "refund" in context.input.lower():
        return billing_agent(context)
    elif "restart" in context.input.lower() or "error" in context.input.lower():
        return tech_agent(context)
    elif context.issue_type == "billing":
        return billing_agent(context)
    elif context.issue_type == "technical":
        return tech_agent(context)
    else:
        return "⚠️ Could not determine issue type. Please provide more info."