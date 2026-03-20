# ClawMingGuang

Skill security armor for OpenClaw and ServerClaw.

`ClawMingGuang` is the project name.  
`龙虾明光铠` is the Chinese brand name.

This repository packages a practical security chain for skills:

- pre-install review
- pre-enable gate
- runtime policy guard
- post-execution audit

The design goal is simple:

Do not put the trust boundary on prompts alone. Put it on deterministic gates, manifests, and runtime controls.

## Why it exists

Skill ecosystems grow fast. Once a claw-based agent starts installing or updating skills, the real problem is no longer discovery alone. The real problem is trust:

- Which skills should be enabled automatically?
- Which ones need manual review?
- Which runtime actions should be blocked even after installation?
- How do operators understand what happened after a failure?

ClawMingGuang focuses on those questions.

## What it includes

- review models for skills
- runtime policy schema
- examples for capability manifests and review outputs
- architecture and threat-model docs
- public reference list for the project and promo video

## Security model

ClawMingGuang treats prompts as advisory, not authoritative.

The project assumes:

- prompts can be bypassed
- long context can dilute constraints
- tools require deterministic checks outside the model
- runtime policy should survive model mistakes

## Package structure

- `src/clawmingguang`
- `docs/architecture.md`
- `docs/threat-model.md`
- `docs/references.md`
- `examples/`
- `media/`

## Acknowledgements

- [Anthropic Claude Code Hooks](https://docs.anthropic.com/en/docs/claude-code/hooks)
- [Anthropic Agent SDK Overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Anthropic Guardrails: Mitigate Jailbreaks](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)
- [Anthropic Guardrails: Reduce Prompt Leak](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak)
- [OpenMist](https://github.com/mistprismlabs/open-mist)
- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawHub Skill Vetter](https://clawhub.ai/spclaudehome/skill-vetter)

