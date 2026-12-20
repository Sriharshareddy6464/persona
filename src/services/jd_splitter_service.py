import re


SECTION_HEADERS = [

    "About Cisco",
    "About the",
    "Responsibilities",
    "Key Responsibilities",
    "Eligibility",
    "Eligibility Criteria",
    "Skills Required",
    "Required Skills",
    "Preferred skills",
    "Benefits",
    "Career Paths",
    "Why Apply",
    "Technical & Professional Skills",
    "Important Note"

]


def split_jd_sections(text: str):

    cleaned = text


    for header in SECTION_HEADERS:

        pattern = rf"({re.escape(header)})"

        cleaned = re.sub(
            pattern,
            r"\n\n=== \1 ===\n",
            cleaned,
            flags=re.IGNORECASE
        )


    sections = {}

    current_section = "general"

    sections[current_section] = []


    for line in cleaned.splitlines():

        line = line.strip()

        if not line:
            continue


        if line.startswith("==="):

            current_section = (

                line
                .replace("===","")
                .strip()
            )

            sections[current_section] = []

            continue


        sections[current_section].append(
            line
        )


    for key in sections:

        sections[key] = " ".join(
            sections[key]
        )


    return sections