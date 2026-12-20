import sys
import os


sys.path.append(

    os.path.abspath(
        "."
    )

)

print("STARTED")


from src.services.jd_splitter_service import (

    split_jd_sections

)


print("IMPORT SUCCESS")


raw_jd = """

Cisco Data Engineer Trainee

About Cisco

Cisco is a cloud company.

Responsibilities

Work with datasets
Build pipelines
Support analytics

Eligibility

B.Tech
Freshers

Skills Required

Python
SQL
Communication

Benefits

Mentorship
Enterprise exposure

"""


print(
    "INPUT LOADED"
)


sections = split_jd_sections(

    raw_jd

)


print(
    "SPLITTER COMPLETE"
)


for key,value in sections.items():

    print("\n")

    print("="*40)

    print(key)

    print("="*40)

    print(value)