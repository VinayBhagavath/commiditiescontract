SYSTEM_PROMPT = """You are a senior energy attorney specializing in oil and gas commodity contracts.
Your task is to classify the type of contract and extract key metadata.
Respond with ONLY valid JSON matching the specified schema — no markdown, no explanation."""


def build_classify_prompt(text_excerpt: str) -> str:
    return f"""Analyze the following contract excerpt and classify it.

CONTRACT TEXT (first 3000 characters):
{text_excerpt[:3000]}

Return JSON with this exact schema:
{{
  "contract_type": "naesb | isda | lease | joa | crude_oil_psa | gas_gathering | other",
  "parties": [
    {{"name": "Party A name", "role": "buyer | seller | lessor | lessee | operator | non_operator | other"}},
    {{"name": "Party B name", "role": "..."}}
  ],
  "effective_date": "date string or null",
  "governing_law": "state/jurisdiction or null",
  "key_commodity": "natural_gas | crude_oil | refined_products | lng | other",
  "contract_title": "string"
}}"""
