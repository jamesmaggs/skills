# Skills

A personal collection of skills for [Claude Code](https://claude.com/claude-code), authored to the portable [Agent Skills](https://agentskills.io/specification) spec.

## Skills

| Skill | Description |
|-------|-------------|
| [adr](./skills/adr/SKILL.md) | Capture architecture decisions as [MADR](https://adr.github.io/madr/) records |
| [brand-voice](./skills/brand-voice/SKILL.md) | Interview to establish a brand's voice, scored on the [four tone-of-voice dimensions](https://www.nngroup.com/articles/tone-of-voice-dimensions/) |
| [color-ramp](./skills/color-ramp/SKILL.md) | Generate a perceptually even, dark-to-light OKLCH colour scale that passes through two exact hex anchors |
| [commit](./skills/commit/SKILL.md) | Stage and commit changes using [Conventional Commits](https://www.conventionalcommits.org) |
| [design-md](./skills/design-md/SKILL.md) | Survey a project's styles, code and docs, then agree each section of a spec-valid [DESIGN.md](https://stitch.google.com/docs/design-md/overview/) with you, choosing between alternatives grounded in what it found |
| [design-system](./skills/design-system/SKILL.md) | Design a new visual design system through an interview and rendered candidates, output as a spec-valid [DESIGN.md](https://stitch.google.com/docs/design-md/overview/) with HTML summary pages and reference component specimens in `docs/design/`, or add a component to an existing one |
| [premortem](./skills/premortem/SKILL.md) | Run a premortem before starting a task — assume it failed, surface why, and fix the gaps first |
| [six-thinking-hats](./skills/six-thinking-hats/SKILL.md) | Review or stress-test an idea from six parallel perspectives (de Bono's Six Thinking Hats) |
| [ubiquitous-language](./skills/ubiquitous-language/SKILL.md) | Build and maintain a project's [ubiquitous language](https://martinfowler.com/bliki/UbiquitousLanguage.html) (DDD) as a glossary in `docs/domain.md`, challenging and sharpening terms as you work |

## Install

This repo is a [Claude Code plugin marketplace](https://code.claude.com/docs/en/plugin-marketplaces).
Add it, then install any skill from the table above by name:

```sh
/plugin marketplace add jamesmaggs/skills
/plugin install <skill>@jamesmaggs   # e.g. commit@jamesmaggs
```

## License

MIT — see [LICENSE](./LICENSE).
