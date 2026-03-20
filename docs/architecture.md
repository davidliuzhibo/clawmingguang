# ClawMingGuang Architecture

## Control points

1. Pre-install review
- inspect metadata
- inspect code patterns
- inspect declared dependencies

2. Pre-enable gate
- block high-risk skills
- require manual review for medium-risk skills with sensitive capabilities

3. Runtime policy guard
- domain allowlist
- writable root restriction
- explicit shell execution permission
- explicit credential access permission

4. Post-execution audit
- record tool usage
- record denied actions
- retain operator overrides

## Design position

ClawMingGuang is not a prompt-only safety layer.

It assumes:

- prompts can be bypassed
- long context can dilute constraints
- tools require deterministic checks outside the model

