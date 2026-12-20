import re


def clean_jd(
        text: str
):

    text = re.sub(

        r"\n+",

        " ",

        text

    )


    text = re.sub(

        r"\s+",

        " ",

        text

    )


    text = text.strip()

    return text