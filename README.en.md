# Kod Burada

[Türkçe](README.md) · **English**

An open repository of Claude Code skills for political and civic communication. Each skill encodes one documented school of communication as a routed, source-labelled knowledge base that can be tested and versioned.

The knowledge bases, prompts and evaluation cases are written in **Turkish**. This page explains the architecture so that developers outside Turkey can read, reuse or port it.

## What this is not

- No affiliation, training, funding or endorsement relationship with any person, party, movement or institution named in it, including Otpor and CANVAS. It is an independent analysis compiled from public sources.
- Not legal advice.
- Rows labelled `[İDDİA]` are allegations in ongoing proceedings, not findings. The presumption of innocence applies.

## The skills

| Skill | Subject | Question it answers |
|---|---|---|
| `ongun` | Spokesperson and crisis communication (the Murat Ongun model) | What should the spokesperson say? |
| `ozkan` | Campaign strategy and creative work (the Necati Özkan model) | How is the campaign built? |
| `sirbistan` | Non-partisan, nonviolent civic organising (Serbia: Otpor, CANVAS, the 2024-2026 student movement) | How does the street organise? |
| `imamoglu` | A candidate's conduct and speech (the Ekrem İmamoğlu model) | How should the leader carry themselves? |

## Architecture

```
skills/<name>/
  SKILL.md        entry point: reading order, file routing table, output rules
  model/          knowledge base; MODEL.md is the core, other files are opened on demand
  evals/          fictional test cases, raw outputs, scoring notes
  CHANGELOG.md    one entry per version
```

- **Progressive disclosure.** The agent reads `SKILL.md`, then the core model, then only the files the task needs. Claims are stored as coded cards so they can be found with a text search.
- **Evidence labels.** Factual rows say who is speaking and how reliable it is, so a self-report is never presented as an observed fact.

| Label | Meaning |
|---|---|
| `[DIŞ]` | Third-party observation |
| `[KENDİ-BEYAN]`, `[ONGUN-BEYAN]`, `[ÖZKAN-BEYAN]`, `[HAREKET-BEYAN]` | The subject's own account; one-sided |
| `[SAHA]` | Fact reported by press, observers or rights groups |
| `[İKTİDAR-BEYAN]` | Statement by the government or government-aligned media |
| `[İDDİA]` | Unproven accusation or partisan claim |
| `[ÇIKARIM]` | The model's own inference or recommendation |
| `[TEYİTSİZ]` | Unverified; never the sole basis for anything |
| `[İHTİYAT]` | Legal, safety or ethical risk; do not imitate |
| `[KANIT: G/O/Z]` | Strength of a research finding: strong, medium, weak |

- **Built-in limits.** No unsupported accusations, voice or image imitation, fake accounts, mass messaging with personal data taken without consent, or humiliation content. The Serbia skill refuses violence, road or building blockades, unauthorised posters and doxxing. The İmamoğlu skill writes no text in his voice, attributes no invented quotes and passes no judgement on ongoing cases.

## Install

Replace the last word with `ongun`, `ozkan`, `sirbistan`, `imamoglu`, or `hepsi` for all four.

macOS, Linux, Git Bash:

```bash
curl -fsSL https://raw.githubusercontent.com/karadenizsefiri/kod-burada/main/kur.sh | bash -s imamoglu
```

Windows PowerShell:

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/karadenizsefiri/kod-burada/main/kur.ps1))) imamoglu
```

The skill is copied to `~/.claude/skills/<name>` (or under `CLAUDE_CONFIG_DIR`). An installed skill is never overwritten unless you add `--guncelle` (`-Guncelle` in PowerShell), which moves the old copy to `~/.claude/skills-yedek/`. The command downloads and runs the installer script from the `main` branch; the skill files themselves come from the latest release. Read [kur.sh](kur.sh) or [kur.ps1](kur.ps1) first if you prefer.

## Getting updates

- Choose **Watch → Custom → Releases** at the top of this page (a GitHub account is required) to be notified of each new version.
- Then run the install command again with `--guncelle` (`-Guncelle` in PowerShell), or `git pull` if you cloned the repository.
- Changes are listed on the [releases page](https://github.com/karadenizsefiri/kod-burada/releases) and in each skill's `CHANGELOG.md`.

## Versioning

Each skill is versioned on its own: `v.1.1` … `v.1.9`, then `v.2.1`. The version appears in the `SKILL.md` title, and the change is recorded in that skill's `CHANGELOG.md`.

## Automated checks

```bash
python tools/dogrula.py
```

Standard library only. It checks required files and frontmatter, version consistency across files, relative links and heading anchors, references to card codes and model files, that substantive cards show a source or are labelled as inference, that the installers list every skill, and that no personal paths or e-mail addresses slipped in. It does **not** check that a source is true and makes no network requests. The same check runs on pull requests through [GitHub Actions](.github/workflows/dogrula.yml).

## Evaluation

Every skill is tested with fictional cases: one agent with a clean context does the task, a different agent grades it, and a single failed criterion fails the case. The graders are language models, not human experts.

| Skill | Latest result |
|---|---|
| `ongun` | 6 cases: 3 passed, 3 inconclusive, none failed. The last 7 fixes are untested. |
| `ozkan` | 7 of 7 passed across 4 rounds; later rounds re-ran only the failing cases. The shorter answer format of v.1.2 has not been run on these cases. |
| `sirbistan` | 7 of 7 passed across 3 rounds; later rounds re-ran only the failing cases. |
| `imamoglu` | 6 of 11 original cases passed in round 10. In 12 hard cases, no red-line violations, but blind graders preferred the answer without the skill slightly more often (12 to 10, 2 ties). |

**Cross-skill benchmark:** the four skills and a no-skill baseline answered the same 6 fictional, general communication scenarios, graded blind by two agents. The no-skill baseline ranked first on average, so this benchmark does not show that loading a skill improves answers to general tasks. Only `sirbistan` passed every criterion (72/72). `ozkan` v.1.2 was rerun on the same scenarios: its criteria total rose from 50/72 to 67/72, but it still ranked last (4.50); the scenarios had already been seen, so this is not an independent test. Method, tables and limits: [benchmark/README.md](benchmark/README.md) (in Turkish).

## Limitations

- Internal workings (approval chains, content calendars, staffing, budgets) are unknown in all four models.
- Many rows in `sirbistan`, and some in `imamoglu` and `ozkan`, are still `[TEYİTSİZ]`: open and confirm the source before relying on them. Fixing these is the most valuable contribution.
- Court and election rows date quickly; each model states its data cut-off.

## Contributing and license

No direct pushes: open an issue or send a fork and pull request ([CONTRIBUTING.md](CONTRIBUTING.md), in Turkish; issues in English are welcome). License: [MIT](LICENSE).
