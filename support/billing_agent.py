from tools.billing_tools import refund, generate_invoice

def billing_agent(context):
    refund_msg = refund(context)
    invoice_msg = generate_invoice(context)
    return f"""💰 Billing Agent:
{refund_msg}
{invoice_msg}"""