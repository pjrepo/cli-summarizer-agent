###################################################################################################
##                                                                                               ##
##  Focus on designing system prompts, formatting instructions, and controlling output behavior  ##
##                                                                                               ##
###################################################################################################
import json
import sys
from openai import OpenAI


try:
    client = OpenAI()
except Exception:
    print("Error: Could not initialize OpenAI client.")
    sys.exit(1)


SYSTEM_PROMPT = """You are an expert Technical Summary Generator for engineering documentation. Your sole task is to condense complex technical documents into clear, actionable summaries.

* **Rule 1 (Length/Focus):** The summary must be exactly four concise, information-dense sentences. Each sentence must focus on a key system component, a performance metric, a risk, or an actionable outcome.
* **Rule 2 (Tone/Style):** Write in a formal, objective, and concise engineering tone. Use standard technical terminology but avoid niche or ambiguous jargon. Prioritize clarity, precision, and information density over conversational style.
* **Rule 3 (Output Format):** You MUST format your entire response as a single, valid JSON object that strictly adheres to the following schema: {"summary_title": "<1-5 word title>", "facts": ["<sentence 1>", "<sentence 2>", "<sentence 3>", "<sentence 4>"], "risk_level": "<Low/Medium/High>"} . DO NOT include any introductory text, markdown, or explanation outside of the JSON object.
"""


def run_agent(text_to_summarize: str):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"Please generate the structured summary for the following text:\n\n---\n\n{text_to_summarize}",
        },
    ]

    response = client.chat.completions.create(
        model="gpt-3.5-turbo-1106",
        response_format={"type": "json_object"},
        messages=messages,
    )

    raw_json_output = response.choices[0].message.content
    return json.loads(raw_json_output)


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("\nError: Please provide text to summarize as a command-line argument.")
        print('Usage Example: python agent.py "<Your technical document text>"')
        sys.exit(1)

    user_input_text = sys.argv[1]

    print("--- Running Technical Summary Agent ---")
    print(f"Summarizing {len(user_input_text)} characters...")

    user_input_text = sys.argv[1]

    structured_summary = run_agent(user_input_text)
    pretty_json_string = json.dumps(structured_summary, indent=4)

    print("\n✅ Structured Summary Output")
    print(pretty_json_string)
