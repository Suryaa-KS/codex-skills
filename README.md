# SOP Generator Skill

Converts a raw meeting transcript into a structured Standard Operating Procedure
(SOP), following a fixed template and writing style so output stays consistent
across runs and machines.

## Requirements

- Codex CLI installed and working (`codex`)
- Python 3.8+
- `pip install -r requirements.txt` (only needed for DOCX export)

## Install

Copy this whole folder into the Codex skills directory:

Windows:
`C:\Users\<username>\.codex\skills\sop-generator\`

macOS/Linux:
`~/.codex/skills/sop-generator/`

Then restart Codex so it re-scans the skills directory.

## Test on this machine

1. Start Codex.
2. Ask: "Generate an SOP from assets/sample-transcript.txt"
3. Compare the output against assets/expected-output.md — section headings and step
   order should match; exact wording may vary slightly.
4. Repeat with the troubleshooting-style fixture: ask "Generate an SOP from
   assets/sample-transcript-support.txt" and compare against
   assets/expected-output-support.md. This one exercises conditional steps and the
   optional Escalation section.

## Test on a second machine

1. Push this folder to a Git repo (GitHub/GitLab/etc.), or otherwise copy it over.
2. On the second machine, clone/copy the folder into its `.codex/skills/` directory.
3. Restart Codex.
4. Run the same test prompt against the same assets/sample-transcript.txt.
5. Confirm the output has the same structure, template, and step order as on the
   first machine.

## Files

- `SKILL.md` — required; tells Codex what this skill does and how to run it
- `references/` — template, extraction rules, writing guidelines, glossary
- `assets/` — sample transcript and expected output, used for testing
- `scripts/` — preprocess.py (clean transcript), export_docx.py (Markdown to DOCX)
