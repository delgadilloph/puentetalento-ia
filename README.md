# PuenteTalento IA: Unbiased Skills-Based Hiring

Final project for the Building AI course

## Summary

PuenteTalento IA turns informal work experience into verified skills profiles, connecting underemployed talent in Paraguay and Spain with companies through unbiased hiring based on abilities rather than age, gender, or degrees.

## Background

In Human Resources, there is a widespread paradox: millions of people are looking for work while companies claim they cannot find talent. This problem takes two distinct forms in the regions this project targets:

* **In Paraguay:** A large percentage of the workforce operates in the informal economy. These individuals possess valuable skills (business management, technical trades, customer service, logistics), but they lack formal diplomas or standard CVs to prove them.
* **In Spain:** Despite having a highly educated population, there are major barriers for youth employment (lack of formal experience) and senior talent (+45 years old), who are often filtered out by traditional Applicant Tracking Systems (ATS) before ever reaching a human interview.

**Personal motivation:** My goal is to use AI not to replace the human element in hiring, but to **democratize opportunities**, remove unconscious bias from recruitment, and make real talent visible.

## How is it used?

The solution is designed for two types of users through an accessible web and mobile interface:

1. **Candidates (Job seekers):** Users have a short guided conversation (via text or voice) with the AI, describing what they have done in their work or community life (e.g., *"I have spent 8 years managing the accounts for my family's shop"*). The AI translates that experience into a structured profile of soft and technical skills, identifies any gaps for their target role, and suggests free learning paths.
2. **Companies and recruiters (HR):** Employers upload the description of the role they need to fill. The system removes unnecessary age or degree requirements and displays **anonymized profiles** (without photo, name, age, or gender) ranked strictly by matching real skills.

### Demo included in this repository
This repository includes a functional Python prototype (`demo_puentetalento.py`) that demonstrates:
- **Basic anonymization** of personal data (name, age, email).
- **Skill extraction** from informal, natural-language descriptions.
- **Matching** against job openings from Paraguay and Spain.

To run it locally (no external libraries required):
```bash
python demo_puentetalento.py
