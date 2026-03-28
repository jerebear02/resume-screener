"""
AI Resume Screener — Flask + Anthropic API
Analyzes how well a resume matches a job description.
"""

import os
import json
import anthropic
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Put your Anthropic API key here
client = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data        = request.get_json()
    resume      = data.get("resume", "").strip()
    job_desc    = data.get("job_description", "").strip()

    if not resume or not job_desc:
        return jsonify({"error": "Both resume and job description are required."}), 400

    prompt = f"""You are an expert technical recruiter at a top tech company like Microsoft or Google.

Analyze how well this resume matches the job description. Be specific and actionable.

RESUME:
{resume}

JOB DESCRIPTION:
{job_desc}

Respond ONLY with a valid JSON object — no preamble, no markdown, no backticks. Use exactly this structure:

{{
  "score": <integer 0-100>,
  "verdict": "<one of: Strong Match | Good Match | Partial Match | Weak Match>",
  "summary": "<2-3 sentence overall assessment>",
  "strengths": ["<strength 1>", "<strength 2>", "<strength 3>"],
  "gaps": ["<gap 1>", "<gap 2>", "<gap 3>"],
  "keywords_matched": ["<keyword 1>", "<keyword 2>", "<keyword 3>", "<keyword 4>", "<keyword 5>"],
  "keywords_missing": ["<keyword 1>", "<keyword 2>", "<keyword 3>", "<keyword 4>", "<keyword 5>"],
  "improvements": ["<specific improvement 1>", "<specific improvement 2>", "<specific improvement 3>"]
}}"""

    try:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        raw = response.content[0].text.strip()
        # Strip markdown fences if present
        raw = raw.replace("```json", "").replace("```", "").strip()
        result = json.loads(raw)
        return jsonify(result)

    except json.JSONDecodeError:
        return jsonify({"error": "Failed to parse AI response. Try again."}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
