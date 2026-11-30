# AI-Powered Internship Matching & Eligibility Assistant
Team The Outliers — Capstone 1 prototype.

## Run locally
Python 3.10+ recommended.
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Run tests: `python -m unittest discover -s tests -v`.
Run evaluation: `python evaluate.py`.

## Method
Two AI-generated CSV files (100 mock internships, 15 fictional students) feed a CSV loader and explainable rule-based ranking engine, then a Streamlit interface. Skill overlap is the fraction of listed skills matched (60 points); exact role (20), location (10), season (10). Missing skills lists earn zero skill points. Graduation year and sponsorship checks are separate; major and experience are displayed but not enforced. No verified eligibility or real job links. No personal data is collected. No trained ML model or external AI API is used.

## Evaluation and limitations
The evaluation compares top-five preferred-role agreement against skill-only ranking. This is a proxy, not independently labeled relevance or evidence of real-world accuracy; role is already part of the weighted score. Synthetic data cannot establish fairness or generalization. Future work: real licensed listings, human relevance labels, resume parsing, broader skill aliases and eligibility criteria. AI assisted data generation, coding and documentation; team review required. ACM 1.2 Avoid harm: avoid false eligibility assurances and real personal data.
