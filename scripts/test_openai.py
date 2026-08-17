from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5.6-luna",
    input="""
You are testing the AI component of Insurance Signal.

Classify this statement:
'I live in Texas and my auto insurance premium suddenly increased by $200 per month.'

Return one short sentence describing the insurance issue.
"""
)

print(response.output_text)