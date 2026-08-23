# Local AI Course Mac Starter

Public starter materials for beginners who want to run a local AI model on a Mac.

Created and primarily maintained by 1083caishui-netizen.

## What this repository is

This repository is a public, beginner-friendly starter kit for Mac users who want to understand local AI before installing heavier tools or downloading large model files.

It focuses on:

- checking whether a Mac is suitable for local model experiments
- explaining the difference between an AI app and a model file
- preparing disk space before downloading models
- recording common beginner errors in plain language
- keeping a public checklist that can be improved over time

The repository intentionally does not include paid course materials, private notes, credentials, model files, or generated user data.

## Who it is for

This starter kit is written for non-programmers:

- people who can use a Mac but do not know Terminal
- people who are new to local AI tools
- people who want a simple installation checklist before downloading multi-gigabyte model files

## Repository contents

- `docs/mac-readiness-checklist.md`: pre-install checklist for Mac users
- `docs/lm-studio-starter.md`: beginner-oriented LM Studio notes
- `docs/model-download-checklist.md`: practical checks before the first large model download
- `docs/model-size-guide.md`: simple model size and memory explanation
- `docs/troubleshooting.md`: common beginner problems and fixes
- `docs/faq.md`: frequently asked beginner questions
- `docs/release-notes.md`: public release notes and maintenance history
- `docs/security-notes.md`: safety notes for scripts and documentation
- `scripts/check_macos_basics.sh`: optional local Mac environment check
- `templates/issue-template.md`: issue template for collecting real beginner problems

## Quick start

1. Read `docs/mac-readiness-checklist.md`.
2. Read `docs/lm-studio-starter.md`.
3. Use `docs/model-size-guide.md` to choose a small first model.
4. Read `docs/model-download-checklist.md` before starting a large download.
5. If something fails, check `docs/troubleshooting.md` and `docs/faq.md`.

Optional local check:

```bash
./scripts/check_macos_basics.sh
```

## Project status

This project is actively maintained as a public starter resource. It is designed to be small, reviewable, and safe to share publicly.

The maintainer updates this repository as tool versions and beginner problems change.

Current public milestone: `v0.1.0`.

## Maintainer

Created and primarily maintained by 1083caishui-netizen.

## License

Released under the MIT License.
