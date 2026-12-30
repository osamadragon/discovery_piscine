# SKILLS.md - HR Recruiter

## Chosen Approach
Separating the system prompt from the user message keeps the recruiter role, tone, and length locked before any candidate profile is sent. Across repeated runs, the model follows the same output contract instead of inventing new layouts. For 47 profiles, that consistency makes ATS parsing and committee review reliable.

## Chosen Format
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Labeled fields are best because fixed keys map reliably to ATS fields.

## First Card Prompts
- System prompt: ATS-friendly card with CANDIDATE, up to 3 SKILLS bullets, and one-sentence VERDICT.
- User prompt template: Uses {candidate_profile} placeholder.
- Without the system prompt, outputs would vary in headings, bullet counts, and filler text.
