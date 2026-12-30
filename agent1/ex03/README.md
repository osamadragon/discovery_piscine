# Exercise 03 - Three Profiles, One Format

## Format Robustness
- Candidate that broke/stressed the format: Candidate 3 (unknown profile), which lacks role and skill data.
- Incomplete profile handling: Added explicit "Unknown" / "Not provided" fallbacks and instructed holding evaluation instead of guessing.
- Prose adaptation: Removed field labels, colons-as-headers, and bullet rules in SYSTEM_PROMPT_PROSE while keeping missing-data guardrails.
