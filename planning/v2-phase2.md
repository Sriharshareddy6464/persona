# Persona V2 — Phase 2 : Resume + JD Intake Layer
Status: 🚧 In Development

Goal:

Introduce Job Description ingestion and create the first Resume ↔ JD intelligence pipeline.

This phase does NOT generate resumes or AI recommendations yet.

Focus:

Resume + JD input handling → session state → structured extraction → comparison foundation.

Ship Rule:

Build
↓
Test
↓
Commit
↓
Document

then move.

---

# Architecture V2

Resume PDF
      ↓

Upload API
      ↓

PDF Extraction
      ↓

Chunking
      ↓

Embeddings
      ↓

ChromaDB
      ↓
                     Job Description
                          ↓
                     JD API
                          ↓
                   Active JD Store
                          ↓
Resume Context + JD Context
              ↓

Retrieval Layer
              ↓

Match Engine
              ↓

Outputs:
- match score
- matched skills
- missing skills
- recommendations

---

# Phase 2.1 — JD Session Foundation

Goal:

Allow system to remember currently active Job Description.

Tasks:

- [ ] extend session store
- [ ] create ACTIVE_JD
- [ ] create set_jd()
- [ ] create get_jd()
- [ ] create clear_jd()

File:

src/core/session_store.py

Target:

```python
ACTIVE_RESUME=None
ACTIVE_JD=None
```

Expected:

System remembers:

- uploaded resume
- current job description

---

# Phase 2.2 — JD Service

Goal:

Create processing layer for job descriptions.

Tasks:

- [ ] create jd_service.py
- [ ] clean text
- [ ] normalize whitespace
- [ ] remove duplicate spaces
- [ ] remove special formatting
- [ ] return clean JD

Create:

src/services/jd_service.py

Functions:

```python
clean_jd()

store_jd()

get_active_jd()
```

Test:

Input:

Senior Cloud Engineer with AWS and Docker experience...

Output:

clean structured text

---

# Phase 2.3 — JD API Endpoint

Goal:

Allow user to submit job description.

Create:

src/api/jd.py

Endpoint:

POST

```text
/jd
```

Input:

```json
{
"jd":"Senior DevOps Engineer with AWS, Docker, Kubernetes..."
}
```

Flow:

receive text
↓
clean text
↓
store active JD
↓
response

Response:

```json
{
"success":true,
"active_jd":true,
"characters":342
}
```

Tasks:

- [ ] create endpoint
- [ ] validate empty input
- [ ] validate length
- [ ] clean JD
- [ ] save session state
- [ ] add error handling

Test:

Swagger works

---

# Phase 2.4 — Register Route

Modify:

src/api/main.py

Add:

```python
from src.api.jd import router as jd_router

app.include_router(
    jd_router
)
```

Test:

Swagger shows:

POST /jd

---

# Phase 2.5 — Resume Skill Extraction

Goal:

Extract structured skills from uploaded resume.

Create:

src/services/skill_service.py

Functions:

```python
extract_resume_skills()
```

V1 method:

keyword extraction

Use:

- AWS
- Docker
- Kubernetes
- Python
- FastAPI
- Terraform
- Linux
- SQL
- Jenkins
- GitHub Actions

Tasks:

- [ ] create predefined skill list
- [ ] scan chunks
- [ ] collect matches
- [ ] remove duplicates

Input:

resume text

Output:

```json
[
"AWS",
"Docker",
"Terraform"
]
```

---

# Phase 2.6 — JD Skill Extraction

Goal:

Extract skills from Job Description.

Add:

```python
extract_jd_skills()
```

Input:

JD

Output:

```json
[
"AWS",
"Kubernetes",
"Redis"
]
```

Tasks:

- [ ] reuse keyword engine
- [ ] normalize casing
- [ ] remove duplicates

---

# Phase 2.7 — Match Service

Goal:

Compare Resume ↔ JD

Create:

src/services/match_service.py

Functions:

```python
calculate_match()
```

Flow:

resume skills

↓

intersection

↓

JD skills

Formula:

match_score=

(number of matched skills
/
number of JD skills)

x100

Example:

Resume:

AWS
Docker
Python

JD:

AWS
Docker
Redis
Kubernetes

Result:

2/4

50%

Output:

```json
{
"score":50,
"matched":[
"AWS",
"Docker"
],

"missing":[
"Redis",
"Kubernetes"
]
}
```

Tasks:

- [ ] compare skills
- [ ] generate match %
- [ ] calculate missing skills

---

# Phase 2.8 — Match API

Goal:

Create complete Resume ↔ JD analysis endpoint

Create:

src/api/match.py

Endpoint:

GET

```text
/match
```

Flow:

active resume
+
active JD

↓

extract resume skills

↓

extract jd skills

↓

calculate score

↓

response

Output:

```json
{
"resume":"resume.pdf",

"score":72,

"matched":[
"AWS",
"Docker",
"FastAPI"
],

"missing":[
"Kubernetes",
"Redis"
]
}
```

Tasks:

- [ ] build endpoint
- [ ] integrate services
- [ ] add validation
- [ ] handle missing JD
- [ ] handle missing resume

---

# Phase 2.9 — Swagger Tests

Tests:

Upload resume

↓

Submit JD

↓

Run:

```text
GET /match
```

Expected:

score visible

matched visible

missing visible

---

# Acceptance Criteria

System can:

✓ upload resume

✓ remember active resume

✓ submit JD

✓ remember active JD

✓ extract resume skills

✓ extract JD skills

✓ compare both

✓ return score

✓ identify gaps

---

# Commit

```bash
git add .

git commit -m "feat(v2): add resume and JD matching foundation"

git push origin dev
```

Tag:

```bash
git tag v2-phase2

git push origin v2-phase2
```

After completion:

Resume PDF
+
JD
↓

score engine

↓

true intelligence layer starts

Next:

V2 Phase 3

AI recommendations
resume generation
cover letter generation
interview preparation