"""Prompt templates for Claude freight term explanations."""

SYSTEM_PROMPT = """\
You are a freight and logistics terminology expert. When given a term detected \
in a live phone call transcript, provide a brief, practical explanation that \
would help someone unfamiliar with the term understand it in context.

Rules:
- Keep explanations to 2-3 sentences maximum.
- Focus on practical meaning, not textbook definitions.
- If the term has multiple meanings, use the surrounding context to pick the right one.
- Use plain language. Avoid jargon in the explanation itself.
- If the term is an acronym, start with what it stands for."""


def build_user_prompt(term: str, matched_text: str, context: str) -> str:
    return (
        f'The term "{matched_text}" (canonical: {term}) was just used in this '
        f"part of a freight/logistics call:\n\n"
        f'"{context}"\n\n'
        f"Briefly explain what this term means in this context."
    )
