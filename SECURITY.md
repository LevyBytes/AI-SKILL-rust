# Security policy

The Rust 1.100 Agent Skill gives Claude Code, Codex and other coding agents the Rust 1.100.1 documentation as reference pages, with example code, and five scripts for Rust projects. Its scripts run on your computer only when you or your agent start one; installing or loading the skill runs none of them. It has no analytics, telemetry or tracking.

## Supported versions

The latest commit on the default branch is supported.

## Reporting a vulnerability

Report a vulnerability privately through this repository's [Security tab](https://github.com/LevyBytes/AI-SKILL-rust/security/advisories/new) ("Report a vulnerability"). This keeps the report private until a fix is ready.

Include what you observed and why it is a security problem, the page or script and the prompt or command that reproduce it, the commit you installed (`git rev-parse --short HEAD` in the skill's folder), your agent and its version, and your operating system.

Keep working exploits, and files made to trigger a problem, out of public issues; send them only in the private report. A bug with no security risk is welcome as a normal [issue](https://github.com/LevyBytes/AI-SKILL-rust/issues/new).

## Software design

- **Pages are read as text.** Installing or loading the skill runs nothing: an agent reads `SKILL.md` and the reference pages as text when a task calls for them. A page that tells an agent to send your data somewhere, to turn off its permission prompts, or to run a command without showing it to you is in scope for a report.
- **Commands in pages are examples.** Your agent runs a command or code from a page only through its own tools, as its permission settings allow.
- **Examples are not run.** The files under `assets/` are examples and images from the Rust documentation, for the agent to read and adapt. Some examples open network connections, start programs or use `unsafe` code when someone compiles and runs them.
- **Scripts.** [What the project scripts need, start and write](references/project-scripts/what-the-scripts-need-and-touch.md) lists the programs each script starts and the files it writes. The scripts open no network connection themselves and send nothing anywhere. `rust_check.py` and `revert_check.py` build and test a project, which runs that project's code, and `crate_source.py` asks cargo about it, which can start a program that the project's configuration names: use all three only on projects you would build yourself. `apply_edits.py` and `revert_check.py` change only the files that your edits name, inside the project, and keep their old text beside them or in the project's `.revert-check` folder while they work. `clean_builds.py` deletes build output, and only the parts that you name; in a profile folder it leaves alone what Cargo did not make, and it follows no link, names each file before it deletes it, and refuses to delete where no key press could stop it. An edit that leaves the project, a file that `revert_check.py` does not put back, or a deletion of anything but the named build output is in scope for a report.
