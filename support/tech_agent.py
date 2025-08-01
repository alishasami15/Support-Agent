from tools.tech_tools import restart_service, diagnose_issue

def tech_agent(context):
    restart_msg = restart_service(context)
    diagnose_msg = diagnose_issue(context)
    return f""" Tech Agent:
{restart_msg}
{diagnose_msg}"""