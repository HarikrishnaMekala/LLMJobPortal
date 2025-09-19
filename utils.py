import os
import pdfplumber
import openai

# ✅ Read API key from environment variable (set it in terminal)
openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file using pdfplumber."""
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text.strip()

def extract_skills_with_llm(text: str) -> list:
    """Call OpenAI LLM to extract skills from given text."""
    if not text:
        return []

    prompt = f"""
    Extract a clean, comma-separated list of professional skills from the following text.
    Only return the skills, nothing else.

    Text:
    {text}
    """

    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=150,
            temperature=0
        )
        raw_output = response["choices"][0]["text"].strip()
        # Clean output into a Python list
        skills = [skill.strip() for skill in raw_output.split(",") if skill.strip()]
        return skills
    except Exception as e:
        print(f"Error extracting skills: {e}")
        return []
