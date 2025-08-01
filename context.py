from pydantic import BaseModel

class SupportContext(BaseModel):
    user_name: str
    is_premium_user: bool
    issue_type: str # billing, technical, general
    input: str
