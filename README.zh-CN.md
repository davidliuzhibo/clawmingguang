# ClawMingGuang / 龙虾明光铠

给 OpenClaw 和 ServerClaw 的技能安全护甲。

`ClawMingGuang` 是项目名。  
`龙虾明光铠` 是中文传播名。

这个仓库聚焦一条可执行的技能安全链：

- 安装前审查
- 启用前 gate
- 运行时策略守卫
- 执行后审计

核心立场很明确：

不要把安全边界只建立在提示词上，而要建立在确定性的 gate、manifest 和运行时控制上。

## 为什么要做这个项目

当 claw 体系里的 agent 开始持续安装或更新 skills，真正的风险就不再只是“会不会装不上”，而是：

- 哪些 skill 可以自动启用？
- 哪些 skill 必须人工复核？
- 哪些运行时行为即使已经安装，也必须继续限制？
- 出现问题之后，操作者如何快速追溯？

ClawMingGuang 就是为这些问题服务的。

## 仓库包含什么

- skill 安全审查模型
- 运行时策略数据结构
- capability manifest 与审查结果示例
- 架构说明与威胁模型文档
- 对外发布和宣传视频使用的参考来源清单

## 安全立场

ClawMingGuang 把提示词视为辅助约束，而不是最终边界。

它默认接受这些现实：

- 提示词可能被绕过
- 长上下文会稀释约束
- 工具调用需要模型外的确定性检查
- 运行时策略要能兜住模型判断错误

## 目录结构

- `src/clawmingguang`
- `docs/architecture.md`
- `docs/threat-model.md`
- `docs/references.md`
- `examples/`
- `media/`

## 鸣谢 / 启发来源

- [Anthropic Claude Code Hooks](https://docs.anthropic.com/en/docs/claude-code/hooks)
- [Anthropic Agent SDK Overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Anthropic Guardrails: Mitigate Jailbreaks](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)
- [Anthropic Guardrails: Reduce Prompt Leak](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak)
- [OpenMist](https://github.com/mistprismlabs/open-mist)
- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawHub Skill Vetter](https://clawhub.ai/spclaudehome/skill-vetter)

