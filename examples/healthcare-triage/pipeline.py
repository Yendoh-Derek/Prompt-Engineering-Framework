import anthropic

client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY environment variable
MODEL = "claude-sonnet-4-20250514"

INTAKE_PROMPT = """
You are a clinical triage assistant.

A patient has submitted intake symptoms and vital signs. Your job is to classify the presentation,
assess priority, and recommend the appropriate care pathway.

Respond in exactly this format:
CLASSIFICATION: [category]
PRIORITY: [low | medium | high | critical]
RECOMMENDED ROUTE: [pathway]
REASONING: [brief justification]

PATIENT REPORT:
{patient_report}
"""

ROUTING_PROMPT = """
You are a hospital routing assistant.

You are given a patient classification, priority, and clinical summary. Recommend the most appropriate department or care pathway.

Respond in exactly this format:
ROUTE: [department or pathway]
RATIONALE: [brief reasoning]

CLASSIFICATION: {classification}
PRIORITY: {priority}
SUMMARY: {summary}
"""


def call_model(prompt_text: str) -> str:
    response = client.completions.create(
        model=MODEL,
        prompt=prompt_text,
        max_tokens=300,
        temperature=0.2,
    )
    return response.completion


def triage_patient(patient_report: str) -> dict:
    prompt = INTAKE_PROMPT.format(patient_report=patient_report)
    output = call_model(prompt).strip()
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    result = {}
    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def route_patient(classification: str, priority: str, summary: str) -> dict:
    prompt = ROUTING_PROMPT.format(
        classification=classification,
        priority=priority,
        summary=summary,
    )
    output = call_model(prompt).strip()
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    result = {}
    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def run_example() -> None:
    patient_report = """
Patient reports chest pain, nausea, and shortness of breath after climbing stairs. Vital signs show a heart rate of 112, blood pressure 142/88, and oxygen saturation 95%.
"""
    triage = triage_patient(patient_report)
    print("--- TRIAGE RESULT ---")
    print(triage)

    routing = route_patient(
        classification=triage.get("CLASSIFICATION", "unknown"),
        priority=triage.get("PRIORITY", "unknown"),
        summary=triage.get("REASONING", ""),
    )
    print("--- ROUTING RESULT ---")
    print(routing)


if __name__ == "__main__":
    run_example()
