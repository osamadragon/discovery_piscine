# Exercise 01 - Format as a Constraint

## Format Tests
- Format A (Labeled fields): PROFILE / STRENGTHS / WATCH OUT lines with no extra text.
- Format B (Bullet list): Short bullets, one sentence maximum each.
- Format C (One-line verdict): SHORTLIST or PASS followed by a colon and reason.
- Recommendation: Format A (labeled fields) is best for ATS parsing because consistent field labels are easier to extract programmatically than prose or bullets.

## Template Difference
USER_PROMPT_TEMPLATE uses the {candidate_profile} placeholder so one template can process any candidate dynamically. That matters for batch runs because every candidate gets identical instructions without editing the script.
