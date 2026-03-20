# Threat Model

## Main risks

1. Prompt injection
2. Malicious skill install
3. Over-privileged skill execution
4. Secret access
5. Arbitrary shell execution
6. Arbitrary file write or delete
7. Unexpected outbound network access

## Security stance

- prompts are advisory
- gates are mandatory
- runtime policy is enforceable
- audit trails are retained

## What this project tries to improve

- reduce trust placed on system prompts alone
- shift control to install / enable / runtime boundaries
- make operator review cheaper and more legible

