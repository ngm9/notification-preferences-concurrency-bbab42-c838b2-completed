from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Header, Response

from app.concurrency import etag_for
from app.middleware.auth import decode_token
from app.models.auth import TokenClaims
from app.models.preferences import PreferencesResponse, PreferencesUpdateRequest
from app.services.preferences_service import apply_preference_updates, fetch_user_preferences

router = APIRouter()


@router.get("/users/{user_id}/preferences", response_model=PreferencesResponse)
def get_preferences(
    user_id: UUID,
    response: Response,
    claims: TokenClaims = Depends(decode_token),
):
    prefs = fetch_user_preferences(claims, user_id)
    response.headers["ETag"] = etag_for(prefs.version)
    return PreferencesResponse(**prefs.model_dump())


@router.put("/users/{user_id}/preferences", response_model=PreferencesResponse)
def update_preferences(
    user_id: UUID,
    body: PreferencesUpdateRequest,
    response: Response,
    claims: TokenClaims = Depends(decode_token),
    if_match: Optional[str] = Header(default=None),
):
    updated = apply_preference_updates(claims, user_id, body, if_match)
    response.headers["ETag"] = etag_for(updated.version)
    return PreferencesResponse(**updated.model_dump())
