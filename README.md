# Rust 1.100 Agent Skill

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](.github/readme-banner.svg)

Rust 1.100.1 official documentation and five project scripts, structured as 13,879 reference pages in 20 subskills for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This skill covers the Rust language, the `std`, `core` and `alloc` APIs, Cargo, `rustc`, Clippy, rustdoc, editions, style, error codes, nightly features, release notes, unsafe Rust, embedded Rust and work on the compiler itself. It also covers Python scripts that run a project's checks, make exact edits, open a dependency's source, show that a test guards a fix and clear old build output.

## Skill Contents

The pages describe Rust 1.100.1 (November 2026), and each API entry keeps its "Stable since" version or feature gate, so an answer can be checked against an older toolchain.

### The Rust Programming Language: ownership, traits, async and projects

[The Rust Programming Language](references/book/README.md) covers ownership and borrowing, structs, enums and patterns, modules, collections, error handling, generics, traits and lifetimes, tests, closures and iterators, smart pointers, concurrency, async, macros, and the guessing game, `minigrep` and web server projects. 543 pages.

### Rust by Example: runnable programs by topic

[Rust by Example](references/by-example/README.md) covers short programs for formatting, custom types, conversions, control flow, functions and closures, modules, generics, traits, macros, error handling, std types, threads, files and testing. 203 pages.

### The Rust Reference: syntax, semantics and layout

[The Rust Reference](references/language/README.md) covers lexical structure and grammar, macros, items, attributes, expressions, patterns, the type system, type layout, destructors and temporaries, name resolution, inline assembly, const evaluation, ABI and linkage, with the rule identifiers the Reference assigns. 509 pages.

### The Rustonomicon: unsafe Rust and FFI

[The Rustonomicon](references/unsafe-rust/README.md) covers data layout, aliasing, variance, drop check, transmutes, uninitialized memory, unwinding, `Send` and `Sync`, atomics, FFI, and building `Vec`, `Arc` and `Mutex` from scratch. 128 pages.

### The Edition Guide: 2015 to 2024 and migration

[The Rust Edition Guide](references/editions/README.md) covers what each edition changed in the language, standard library, Cargo and rustfmt, and how to migrate a crate. 86 pages.

### The Style Guide: how rustfmt formats code

[The Rust Style Guide](references/style/README.md) covers indentation, items, statements, expressions, types and `Cargo.toml`, with the reasons behind the choices. 51 pages.

### std: files, networking, processes, threads and collections

[Standard library (`std`)](references/std/README.md) covers the items std itself defines, among them `fs`, `io`, `net`, `process`, `thread`, `env`, `time`, `sync` and `HashMap`, plus every keyword and built-in attribute, and routes to the modules it re-exports from `core` and `alloc`. 1,144 pages.

### core: primitives, Option, Result, iterators and SIMD intrinsics

[Core library (`core`)](references/core/README.md) covers primitive types and their methods, `Option`, `Result`, iterators, slices, strings, formatting, operators, pointers, cells, atomics, `mem`, `ptr` and the vendor intrinsics of `core::arch`. 6,187 pages.

### alloc: Vec, String, Box, Rc, Arc and ordered collections

[Allocation library (`alloc`)](references/alloc/README.md) covers `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque`, `BinaryHeap`, `LinkedList` and allocation. 709 pages.

### proc_macro and test: crates shipped with the compiler

[`proc_macro` and `test` crates](references/compiler-crates/README.md) covers the token types procedural macros work with and the unstable benchmark and test harness crate. 97 pages.

### The Cargo Book: manifests, dependencies, features and commands

[The Cargo Book](references/cargo/README.md) covers the guide, the manifest and configuration reference, dependency resolution, features, workspaces, profiles, build scripts, registries, SemVer rules, unstable features, every command, and the changelog from Cargo 1.30. 623 pages.

### Clippy: every lint, configuration and writing new lints

[Clippy documentation](references/clippy/README.md) covers every Clippy lint with its group, its reasons and its example, lint groups, `clippy.toml` options, continuous integration and how Clippy lints are written. 992 pages.

### The rustdoc Book: doc comments, doctests and intra-doc links

[The rustdoc Book](references/rustdoc/README.md) covers what to document, the `#[doc]` attribute, doctests, linking by name, rustdoc lints, search, and stable and unstable options. 120 pages.

### The rustc Book: options, lints, targets, PGO and coverage

[The rustc Book](references/compiler/README.md) covers command-line and codegen options, every built-in lint with its example and explanation, `cfg` checking, target tiers and platform pages, PGO, coverage, LTO, exploit mitigations and symbol mangling. 619 pages.

### Error codes: cause, example and fix for each E code

[Compiler error codes](references/error-codes/README.md) covers every error code the compiler documents, grouped by subject, and the retired codes. 514 pages.

### The Unstable Book: feature gates and -Z flags

[The Rust Unstable Book](references/unstable-features/README.md) covers nightly language features, library features with the items each one gates, `-Z` compiler flags and compiler environment variables, with tracking issues. 203 pages.

### Release notes: Rust 0.1 to 1.100.1

[Rust release notes](references/releases/README.md) covers language, compiler, library, Cargo and compatibility changes of every release, by year. 306 pages.

### The Embedded Rust Book: no_std on microcontrollers

[The Embedded Rust Book](references/embedded/README.md) covers hardware setup, QEMU, memory-mapped registers, HALs, exceptions and interrupts, static guarantees, concurrency, C interoperability and design patterns. 94 pages.

### The rustc development guide: working on the compiler

[Rust Compiler Development Guide](references/compiler-development/README.md) covers building, testing, debugging and contributing to `rustc`, bootstrapping, queries, the AST, HIR, THIR and MIR, type checking, trait solving, borrow checking, code generation and debug information. 741 pages.

### Project scripts: checks, edits, dependency source, test proof and cleanup

[Project scripts](references/project-scripts/README.md) holds five Python scripts: `rust_check.py` runs a project's checks and prints one short result; `apply_edits.py` replaces exact text in several files as one change; `crate_source.py` opens a dependency in the version the project uses; `revert_check.py` shows that a test fails without its fix; `clean_builds.py` lists what builds left on the disk and deletes the parts you choose, with every file named and any key to stop it. The scripts run on Python 3.10 or later with its standard library. 9 pages.

## Example Queries

- "The compiler reports E0382 on a value I pass to a function twice. What are my options?"
- "Which `HashMap` entry method inserts a default only when the key is missing?"
- "When are temporaries in a `match` scrutinee dropped, and what changed in the 2024 edition?"
- "Run this project's checks and tell me what fails."

The skill loads automatically when a request matches its scope. It can also be called by name: `/rust` in Claude Code, `$rust` in Codex.

## Installation

### Installation with npx

**Requirements:** [Node.js](https://nodejs.org/en/download) 22.20 or later, and [Git](https://git-scm.com/downloads).

```sh
npx skills add LevyBytes/AI-SKILL-rust
```

The [skills CLI](https://github.com/vercel-labs/skills) prompts for the agents and for project or account installation. It sends anonymous usage data to [skills.sh](https://www.skills.sh/). Set `DISABLE_TELEMETRY=1` to disable this.

### Shared Installation

One copy of the skill is stored in a central folder and linked into each agent's skills folder, so all agents and projects use the same copy.

Links also enable and disable skills on demand, so context is optimized for each task. Agents load the name and description of every linked skill into context; linking the skills a task needs keeps that context focused.

- **Enable:** link the skill into an agent's skills folder. In Claude Code and Codex, a link in a project's `.claude/skills` or `.agents/skills` folder enables it for that project.
- **Disable:** remove the link. The skill stays in the central folder, ready to be linked again.

The examples use `D:\SKILLS` on Windows and `~/SKILLS` on Linux, stored in the environment variable `$env:SKILLS` (`$SKILLS` on Linux). Any folder and variable name can be used.

A scripted installation is available from my [skill-drafting](https://github.com/LevyBytes/AI-skill-drafting) skill, which holds agent skills to a higher standard than the [Agent Skills specification](https://agentskills.io/specification) and links one copy to all your agents to save storage space and share improvements. One command saves the variable, creates the folders, clones the skill and links it into `~/.claude/skills` and `~/.agents/skills`. A second command links it for Google Antigravity. `--skills-root` sets the folder and `--variable` sets the variable name.

<details>
<summary>Windows directions - expand for commands</summary>

#### Scripted Installation

**Requirements:** Python 3.12 or later, and Git.

1. Download [`install_skill.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/install_skill.py):

   ```powershell
   Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/LevyBytes/AI-skill-drafting/HEAD/scripts/install_skill.py" -OutFile install_skill.py
   ```

2. Preview the plan:

   ```powershell
   python install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root "D:\SKILLS" --variable SKILLS
   ```

3. Install the skill:

   ```powershell
   python install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root "D:\SKILLS" --variable SKILLS --apply
   ```

4. Link the skill for Google Antigravity:

   ```powershell
   python install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root "D:\SKILLS" --variable SKILLS --into "$HOME\.gemini\config\skills" --apply
   ```

5. Open a new terminal to load `SKILLS`.

#### Manual Installation

**Requirements:** Git.

1. Save `SKILLS` for the Windows account:

   ```powershell
   setx SKILLS "D:\SKILLS"
   ```

2. Set `SKILLS` in the current terminal:

   ```powershell
   $env:SKILLS = "D:\SKILLS"
   ```

3. Create the `SKILLS` folder:

   ```powershell
   New-Item -ItemType Directory -Force -Path $env:SKILLS
   ```

4. Clone the skill:

   ```powershell
   git clone https://github.com/LevyBytes/AI-SKILL-rust "$env:SKILLS\rust"
   ```

5. Create the Claude Code skills folder:

   ```powershell
   New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills"
   ```

6. Link the skill for Claude Code:

   ```powershell
   New-Item -ItemType Junction -Path "$HOME\.claude\skills\rust" -Target "$env:SKILLS\rust"
   ```

7. Create the skills folder shared by the other agents:

   ```powershell
   New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills"
   ```

8. Link the skill for the other agents:

   ```powershell
   New-Item -ItemType Junction -Path "$HOME\.agents\skills\rust" -Target "$env:SKILLS\rust"
   ```

9. Create the Google Antigravity skills folder:

   ```powershell
   New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills"
   ```

10. Link the skill for Google Antigravity:

    ```powershell
    New-Item -ItemType Junction -Path "$HOME\.gemini\config\skills\rust" -Target "$env:SKILLS\rust"
    ```

#### Enabling and Disabling the Skill

- Disable the skill in Claude Code:

  ```powershell
  (Get-Item "$HOME\.claude\skills\rust").Delete()
  ```

- Disable the skill in the other agents:

  ```powershell
  (Get-Item "$HOME\.agents\skills\rust").Delete()
  ```

- Disable the skill in Google Antigravity:

  ```powershell
  (Get-Item "$HOME\.gemini\config\skills\rust").Delete()
  ```

- Enable the skill again with the link commands in steps 6, 8 and 10 of Manual Installation.

</details>

<details>
<summary>Linux directions - expand for commands</summary>

#### Scripted Installation

**Requirements:** Python 3.12 or later, and Git.

1. Download [`install_skill.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/install_skill.py):

   ```sh
   curl -fsSLO https://raw.githubusercontent.com/LevyBytes/AI-skill-drafting/HEAD/scripts/install_skill.py
   ```

2. Preview the plan:

   ```sh
   python3 install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root ~/SKILLS --variable SKILLS
   ```

3. Install the skill:

   ```sh
   python3 install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root ~/SKILLS --variable SKILLS --apply
   ```

4. Link the skill for Google Antigravity:

   ```sh
   python3 install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root ~/SKILLS --variable SKILLS --into ~/.gemini/config/skills --apply
   ```

5. Open a new terminal to load `SKILLS`.

#### Manual Installation

**Requirements:** Git.

1. Save `SKILLS` in `~/.bashrc`:

   ```sh
   echo 'export SKILLS="$HOME/SKILLS"' >> ~/.bashrc
   ```

2. Set `SKILLS` in the current terminal:

   ```sh
   export SKILLS="$HOME/SKILLS"
   ```

3. Create the `SKILLS` folder:

   ```sh
   mkdir -p "$SKILLS"
   ```

4. Clone the skill:

   ```sh
   git clone https://github.com/LevyBytes/AI-SKILL-rust "$SKILLS/rust"
   ```

5. Create the Claude Code skills folder:

   ```sh
   mkdir -p ~/.claude/skills
   ```

6. Link the skill for Claude Code:

   ```sh
   ln -s "$SKILLS/rust" ~/.claude/skills/rust
   ```

7. Create the skills folder shared by the other agents:

   ```sh
   mkdir -p ~/.agents/skills
   ```

8. Link the skill for the other agents:

   ```sh
   ln -s "$SKILLS/rust" ~/.agents/skills/rust
   ```

9. Create the Google Antigravity skills folder:

   ```sh
   mkdir -p ~/.gemini/config/skills
   ```

10. Link the skill for Google Antigravity:

    ```sh
    ln -s "$SKILLS/rust" ~/.gemini/config/skills/rust
    ```

#### Enabling and Disabling the Skill

- Disable the skill in Claude Code:

  ```sh
  rm ~/.claude/skills/rust
  ```

- Disable the skill in the other agents:

  ```sh
  rm ~/.agents/skills/rust
  ```

- Disable the skill in Google Antigravity:

  ```sh
  rm ~/.gemini/config/skills/rust
  ```

- Enable the skill again with the link commands in steps 6, 8 and 10 of Manual Installation.

</details>

## Supported Agents

| Agent | Skills folder |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills` |
| [Google Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills` |
| [Grok Build](https://docs.grok.com/build/agents-window/skills) (formerly Cursor) | `~/.agents/skills` |
| [Pi](https://pi.dev/docs/latest/skills) | `~/.agents/skills` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/HEAD/packages/skill/skill-filesystem/README.md) | `~/.agents/skills` |

## Skill Conformance

This skill meets the [Agent Skills specification](https://agentskills.io/specification), the open standard originally developed by Anthropic, and exceeds its format requirements.

## Contributing

Pull requests are accepted from approved contributors. Open an issue that describes the proposed change; the maintainer reviews the issue and the GitHub account before approval. See [CONTRIBUTING](.github/CONTRIBUTING.md). This is to deal with the unsolicited advertisements and bot spam that now permeate the GitHub community.

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/) and arrange it by subject, as [source provenance](references/source-provenance.md) records. Report errors by opening an issue.

The Embedded Rust Book pages are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), as [NOTICE](NOTICE) records. Rust and Cargo are trademarks of the Rust Foundation.

Rust 1.100 Agent Skill is dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
