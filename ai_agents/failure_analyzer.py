from openai import OpenAI

client = OpenAI()

def analyze_failure(error_log: str):
    prompt = f"""
    You are a senior QA engineer.

    Analyze this test failure and provide:
    1. Root cause
    2. Suggested fix
    3. Severity level

    Error:
    {error_log}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    sample_error = "AssertionError: expected 200 but got 401"
    print(analyze_failure(sample_error))