import re

from src.services.jd_splitter_service import (
    split_jd_sections
)


def extract_list_items(text):

    items = re.findall(

        r"(?:•|-|\n)(.+)",

        text

    )

    return [

        x.strip()

        for x in items

        if len(
            x.strip()
        ) > 2

    ]


def extract_jd_structure(
        text: str
):

    sections = split_jd_sections(
        text
    )


    result = {

        "role": {},

        "job_type": {},

        "requirements": {},

        "eligibility": {},

        "responsibilities": [],

        "skills": [],

        "benefits": [],

        "career_paths": [],

        "company": {}

    }


    general = sections.get(
        "general",
        ""
    )


    role = re.search(

        r"Role\s*[:\-]?\s*(.+?)\sLocation",

        general,

        re.IGNORECASE

    )

    if role:

        result["role"]["title"]=(

            role.group(1)
            .strip()

        )


    location = re.search(

        r"Location\s*[:\-]?\s*(.+?)\sQualification",

        general,

        re.IGNORECASE

    )

    if location:

        result["job_type"]["location"]=(

            location.group(1)
            .strip()

        )


    exp = re.search(

        r"Experience\s*[:\-]?\s*(.+?)\sBatch",

        general,

        re.IGNORECASE

    )

    if exp:

        result["requirements"]["experience"]=(

            exp.group(1)
            .strip()

        )


    degree = re.search(

        r"Qualification\s*[:\-]?\s*(.+?)\sExperience",

        general,

        re.IGNORECASE

    )

    if degree:

        result["eligibility"]["degree"]=(

            degree.group(1)
            .strip()

        )


    company = re.search(

        r"Company\s*[:\-]?\s*(.+?)\sRole",

        general,

        re.IGNORECASE

    )

    if company:

        result["company"]["name"]=(

            company.group(1)
            .strip()

        )


    responsibilities=sections.get(

        "Responsibilities",

        ""

    )

    result["responsibilities"]=(

        extract_list_items(
            responsibilities
        )

    )


    skills=sections.get(

        "Skills Required",

        ""

    )

    result["skills"]=(

        extract_list_items(
            skills
        )

    )


    benefits=sections.get(

        "Benefits",

        ""

    )

    result["benefits"]=(

        extract_list_items(
            benefits
        )

    )


    careers=sections.get(

        "Career Paths",

        ""

    )

    result["career_paths"]=(

        extract_list_items(
            careers
        )

    )


    return result