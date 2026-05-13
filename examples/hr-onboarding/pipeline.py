import anthropic

client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY environment variable
MODEL = "claude-sonnet-4-20250514"

JD_PROMPT = """
You are an HR content specialist.

Create a structured job description from the provided role briefing.

Output in this format:
## [Role Title]

**Overview:**
{text}

**Key responsibilities:**
- [item]

**Required qualifications:**
- [item]

**Preferred qualifications:**
- [item]

**What we offer:**
- [item]

ROLE TITLE: {role_title}
SUMMARY: {summary}
RESPONSIBILITIES: {responsibilities}
REQUIRED QUALIFICATIONS: {required_qualifications}
PREFERRED QUALIFICATIONS: {preferred_qualifications}
BENEFITS: {benefits}
"""

QUESTION_PROMPT = """
You are an interview planner.

Generate 10 interview questions for the specified role, separated into technical, behavioural, and scenario categories.

Output in this format:
Technical skills:
1. [question]
...
Behavioural fit:
1. [question]
...
Role-specific scenario:
1. [question]
...

ROLE TITLE: {role_title}
RESPONSIBILITIES: {responsibilities}
COMPETENCIES: {core_competencies}
EXPERIENCE LEVEL: {experience_level}
"""

PLAN_PROMPT = """
You are an interview planning specialist.

Create a concise interview plan from the role description and interview question categories.

Output in this format:
Interview focus:
[text]

evaluation criteria:
- [technical skills criterion]
- [behavioural fit criterion]
- [scenario reasoning criterion]

Suggested structure:
1. [phase 1]
2. [phase 2]
3. [phase 3]

ROLE TITLE: {role_title}
RESPONSIBILITIES: {responsibilities}
COMPETENCIES: {core_competencies}
INTERVIEW QUESTIONS: {interview_questions}
"""


def call_model(prompt_text: str) -> str:
    response = client.completions.create(
        model=MODEL,
        prompt=prompt_text,
        max_tokens=400,
        temperature=0.3,
    )
    return response.completion


def generate_job_description(role_title: str, summary: str, responsibilities: str, required_qualifications: str, preferred_qualifications: str, benefits: str) -> str:
    prompt = JD_PROMPT.format(
        role_title=role_title,
        summary=summary,
        responsibilities=responsibilities,
        required_qualifications=required_qualifications,
        preferred_qualifications=preferred_qualifications,
        benefits=benefits,
    )
    return call_model(prompt).strip()


def generate_interview_questions(role_title: str, responsibilities: str, core_competencies: str, experience_level: str) -> str:
    prompt = QUESTION_PROMPT.format(
        role_title=role_title,
        responsibilities=responsibilities,
        core_competencies=core_competencies,
        experience_level=experience_level,
    )
    return call_model(prompt).strip()


def generate_interview_plan(role_title: str, responsibilities: str, core_competencies: str, interview_questions: str) -> str:
    prompt = PLAN_PROMPT.format(
        role_title=role_title,
        responsibilities=responsibilities,
        core_competencies=core_competencies,
        interview_questions=interview_questions,
    )
    return call_model(prompt).strip()


def run_example() -> None:
    role_title = "Customer Success Manager"
    summary = "Lead customer onboarding and retention for enterprise accounts."
    responsibilities = "Own onboarding, reduce churn, collaborate with sales and product, and manage escalations."
    required_qualifications = "3-5 years in SaaS customer success, strong communication, relationship management."
    preferred_qualifications = "Experience with enterprise accounts, CRM systems, and customer health scoring."
    benefits = "Flexible work, growth opportunities, health benefits."

    jd = generate_job_description(
        role_title,
        summary,
        responsibilities,
        required_qualifications,
        preferred_qualifications,
        benefits,
    )
    print("--- JOB DESCRIPTION ---")
    print(jd)

    questions = generate_interview_questions(
        role_title,
        responsibilities,
        "customer empathy, account management, problem solving, communication",
        "Mid-level",
    )
    print("--- INTERVIEW QUESTIONS ---")
    print(questions)

    plan = generate_interview_plan(
        role_title,
        responsibilities,
        "customer empathy, account management, problem solving, communication",
        questions,
    )
    print("--- INTERVIEW PLAN ---")
    print(plan)


if __name__ == "__main__":
    run_example()
