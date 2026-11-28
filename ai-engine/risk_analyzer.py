import json
import urllib.request
import urllib.error
import argparse

OLLAMA_URL = "http://172.17.0.1:11434/api/generate"
MODEL = "llama3.2:1b"


def analyze_risk(terraform_plan):

    prompt = f"""
You are an AWS and Terraform security expert.

Analyze the following Terraform infrastructure plan.

Identify:
1. Security risks
2. Infrastructure risks
3. Cost risks
4. Misconfigurations
5. Recommended fixes

Give each risk a severity:
HIGH, MEDIUM, or LOW.

Terraform Plan:
{terraform_plan}
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result.get("response", "No response received")

    except urllib.error.URLError as error:
        return f"Ollama connection failed: {error}"


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Terraform AI Risk Analyzer"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Terraform plan text file"
    )

    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as file:
        plan = file.read()

    print("\n===== TERRAFORM AI RISK ANALYSIS =====\n")

    report = analyze_risk(plan)

    print(report)

    print("\n===== ANALYSIS COMPLETED =====")
