from fastapi import APIRouter
from pydantic import BaseModel

from src.core.session_store import (
    set_jd
)

from src.services.jd_cleaner_service import (
    clean_jd
)

from src.services.jd_parser_service import (
    extract_jd_structure
)


router = APIRouter()


class JDRequest(
    BaseModel
):

    jd: str


@router.post("/jd")
def upload_jd(
        request: JDRequest
):

    cleaned = clean_jd(

        request.jd

    )

    parsed = extract_jd_structure(

        cleaned

    )

    set_jd(

        cleaned

    )

    return {

        "success": True,

        "parsed": parsed

    }