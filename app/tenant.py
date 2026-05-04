from fastapi import Header, HTTPException

def get_tenant_id(x_tenant_id: str = Header(...)):
    if not x_tenant_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Missing or invalid tenant ID"
        )
    return x_tenant_id
