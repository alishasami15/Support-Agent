from context import SupportContext

def restart_service(context: SupportContext) -> str:
    if context.issue_type == "technical":
        return f"🔄 Service restarted for {context.user_name}."
    return " Cannot restart service: not a technical issue."

def diagnose_issue(context: SupportContext) -> str:
    return f" Diagnosing issue for {context.user_name}."