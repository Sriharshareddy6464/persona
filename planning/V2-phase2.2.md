# Persona V2 — JD Intelligence Extraction Layer

Goal:

Convert raw JD text into structured data.

Raw:

1000+ lines

↓

Structured:

role
job_type
requirements
eligibility
responsibilities
company

---

Step 1

Create:

src/services/jd_parser.py

---

Step 2

Initial extraction:

Use regex + keyword matching

NOT LLM

Reason:

predictable
fast
cheap
deterministic

---

Full file:

```python
import re


def extract_jd_structure(
        text:str
):

    result={

        "role":{},

        "job_type":{},

        "requirements":{},

        "eligibility":{},

        "responsibilities":[],

        "company":{}

    }


    # role


    role_match=re.search(

        r"Role\s*[:\-]?\s*(.+)",

        text,

        re.IGNORECASE

    )


    if role_match:

        result["role"]={

            "title":

            role_match.group(
                1
            ).strip()

        }



    # location


    location_match=re.search(

        r"Location\s*[:\-]?\s*(.+)",

        text,

        re.IGNORECASE

    )


    if location_match:

        result[

            "job_type"

        ][

            "location"

        ]=location_match.group(
            1
        ).strip()



    # experience


    exp_match=re.search(

        r"Experience\s*[:\-]?\s*(.+)",

        text,

        re.IGNORECASE

    )


    if exp_match:

        result[

            "requirements"

        ][

            "experience"

        ]=exp_match.group(
            1
        ).strip()



    # qualification


    qualification_match=re.search(

        r"Qualification\s*[:\-]?\s*(.+)",

        text,

        re.IGNORECASE

    )


    if qualification_match:

        result[

            "eligibility"

        ][

            "degree"

        ]=qualification_match.group(
            1
        ).strip()



    # company


    company_match=re.search(

        r"Company\s*[:\-]?\s*(.+)",

        text,

        re.IGNORECASE

    )


    if company_match:

        result[

            "company"

        ][

            "name"

        ]=company_match.group(
            1
        ).strip()



    return result
```

---

Step 3

Modify:

jd.py

Add:

```python
from src.services.jd_parser import (
extract_jd_structure
)
```

Replace:

```python
set_jd(cleaned)
```

with:

```python
structured=extract_jd_structure(
cleaned
)

set_jd(
structured
)
```

Return:

```python
return{

"success":True,

"parsed":
structured

}
```

---

Test:

paste Cisco JD

Expected:

{
role:
Data Engineer Trainee

location:
Bangalore

experience:
Freshers

qualification:
B.Tech
}