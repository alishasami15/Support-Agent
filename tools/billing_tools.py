from context import SupportContext

def refund(context: SupportContext) -> str:
    if context.is_premium_user:
        return f" Refund issued for {context.user_name}."
    return " Refunds are only available to premium users."

def generate_invoice(context: SupportContext) -> str:
    return f" Invoice generated for {context.user_name}."