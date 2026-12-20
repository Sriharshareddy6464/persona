# src/services/jd_service.py

import re


def clean_jd(
        text: str
):

    # remove extra spaces

    text = re.sub(

        r"\s+",

        " ",

        text

    )

    # remove leading/trailing spaces

    text = text.strip()

    return text


def validate_jd(
        text: str
):

    if len(

        text.strip()

    ) == 0:

        return {

            "success": False,

            "message":
            "Job description empty"

        }

    if len(text) < 30:

        return {

            "success": False,

            "message":
            "JD too short"

        }

    return {

        "success": True

    }