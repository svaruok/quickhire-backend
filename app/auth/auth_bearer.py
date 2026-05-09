from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.auth_handler import verify_token

class JWTBearer(HTTPBearer):

    def __init__(self, allowed_roles=None, auto_error=True):

        super().__init__(auto_error=auto_error)

        self.allowed_roles = allowed_roles

    async def __call__(self, request: Request):

        credentials: HTTPAuthorizationCredentials = await super().__call__(request)

        if credentials:

            payload = verify_token(credentials.credentials)

            if payload is None:

                raise HTTPException(
                    status_code=403,
                    detail="Invalid token"
                )

            # Role check
            if self.allowed_roles:

                user_role = payload.get("role")

                if user_role not in self.allowed_roles:

                    raise HTTPException(
                        status_code=403,
                        detail="Access denied"
                    )

            return payload

        raise HTTPException(
            status_code=403,
            detail="Invalid authorization"
        )