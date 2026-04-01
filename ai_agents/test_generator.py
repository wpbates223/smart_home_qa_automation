from openai import OpenAI

client = OpenAI()

def generate_test_cases(user_story: str):
    prompt = f"""
    You are a QA engineer.

    Generate structured test cases for the following feature:
    {user_story}

    Include:
    - Positive cases
    - Negative cases
    - Edge cases
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    story = "User can update thermostat temperature"
    print(generate_test_cases(story))