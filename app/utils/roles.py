from fastapi import HTTPException

def check_role(role: str, allowed_roles: list):
    if role not in allowed_roles:
        raise HTTPException(status_code=403, detail="Access Denied")