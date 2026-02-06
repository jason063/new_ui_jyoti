import re

data = """{'messages': [SystemMessage(content='You are a PII sanitization engine.
Rules:
- Do NOT answer questions
- Do NOT add explanations
- Do NOT generate new text
- Do NOT ask follow-up questions
- Only return the input text AFTER PII masking/redaction
- If no PII is present, return the input exactly as-is

', additional_kwargs={}, response_metadata={}, id='1e540ad2-2fc4-4f0f-889d-102858d454d3'), HumanMessage(content='Anand Kumar(L088235) not able to see the Security document in draft [REDACTED_EMAIL],  [REDACTED_EMAIL]', additional_kwargs={}, response_metadata={}, id='89bbfa52-5de2-4c77-baf6-6bc9bf2dc2fa'), HumanMessage(content="System: You are a PII sanitization engine..."""
# ↑ replace with your variable

pattern = r"HumanMessage\(content='(.*?)'"
match = re.search(pattern, data, re.DOTALL)

if match:
    result = match.group(1)
    print(result)
