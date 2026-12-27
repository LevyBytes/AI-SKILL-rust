# Rust 1.100 Agent Skill

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](.github/readme-banner.svg)

Gives Claude Code, Codex and other coding agents the official Rust 1.100.1 documentation as 13,870 reference pages in 19 areas: The Rust Programming Language, Rust by Example, the Reference, the Rustonomicon, the complete std, core and alloc API with vendor intrinsics, Cargo, rustc options, lints and targets, error codes, Clippy, rustdoc, editions, style, nightly features, release notes, embedded Rust and the compiler development guide. The text and code are copied word for word from the release's source, so an agent checks a signature, rule or flag against the exact version. Five scripts do the chores that come back in every project: check rounds with the result taken from cargo itself, exact edits, a look into a dependency's source, proof that a test guards a fix, and clearing old build output that fills the disk.

## Install

### Quick install

This needs [Node.js](https://nodejs.org/en/download) 22.20 or newer and [Git](https://git-scm.com/downloads), and uses the open source [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add LevyBytes/AI-SKILL-rust
```

It asks which of your agents should get the skill, and whether to install it for the current project or your whole account. The CLI sends anonymous usage data to [skills.sh](https://www.skills.sh/), such as the repository, the skill and the agents you chose, and asks it for the skill's security audit results. Setting `DISABLE_TELEMETRY=1` turns off both.

### One copy for every agent

These commands make a skills folder, copy this skill into it, and link it into the folders Claude Code and Codex load skills from. Linking saves storage space: every agent and project uses the one copy in the skills folder instead of keeping a duplicate of its own, and an update to that copy reaches all of them. The example keeps the skills folder at `D:\dev\SKILLS` on Windows and `~/dev/SKILLS` on Linux, and names it with an environment variable, `DEVSKILLS`; any folder works. Copying the repository needs [Git](https://git-scm.com/downloads).

<details>
<summary>Windows directions - expand for commands</summary>

These commands run in PowerShell.

[`install_skill.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/install_skill.py), from the skill-drafting skill, does every step in this section in one run. It needs Python 3.12 or newer and Git. It prints each step as it goes; without `--apply` it prints the plan and changes nothing.

This downloads `install_skill.py` into the current folder:

```powershell
Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/LevyBytes/AI-skill-drafting/HEAD/scripts/install_skill.py" -OutFile install_skill.py
```

This installs the skill: it saves `DEVSKILLS` as `D:\dev\SKILLS` for your Windows account when it is not saved yet, makes the folders, copies the repository into `SKILLS\rust` and links it into `~/.claude/skills` and `~/.agents/skills`. Open a new terminal afterwards so it has `DEVSKILLS`:

```powershell
python install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root "D:\dev\SKILLS" --apply
```

To run each step yourself instead:

This saves `DEVSKILLS` for your Windows account, so every terminal opened from now on has it:

```powershell
setx DEVSKILLS "D:\dev\SKILLS"
```

This sets `DEVSKILLS` in the current terminal too, since `setx` reaches only terminals opened afterwards:

```powershell
$env:DEVSKILLS = "D:\dev\SKILLS"
```

This makes the `dev` folder on drive D:, and changes nothing if it already exists:

```powershell
New-Item -ItemType Directory -Force -Path "D:\dev"
```

This makes the `SKILLS` folder inside `dev`, at the path `DEVSKILLS` holds:

```powershell
New-Item -ItemType Directory -Force -Path $env:DEVSKILLS
```

This copies the skill's repository into a folder of the skill's own name, `rust`, without the repository's `AI-SKILL-` prefix:

```powershell
git clone https://github.com/LevyBytes/AI-SKILL-rust "$env:DEVSKILLS\rust"
```

Linking takes four commands, which make the agents' skills folders and link the skill into them. [`link_skills.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/link_skills.py), from the skill-drafting skill, does all four in one run, and these two commands use it instead.

This copies the skill-drafting skill, which holds the script, into `SKILLS` the same way:

```powershell
git clone https://github.com/LevyBytes/AI-skill-drafting "$env:DEVSKILLS\skill-drafting"
```

This links the skill into `~/.claude/skills` and `~/.agents/skills`, making either folder when it is missing. The script reads the skills folder from `DEVSKILLS`, needs Python 3.12 or newer, and links every skill in `SKILLS` when `--skill` is left out:

```powershell
python "$env:DEVSKILLS\skill-drafting\scripts\link_skills.py" --skill rust --apply
```

Without the script, these four commands do the same by hand:

This makes Claude Code's personal skills folder, `~/.claude/skills`, and changes nothing if it already exists:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills"
```

This links the skill into it as a directory junction, a Windows folder link that needs no administrator rights, so Claude Code loads the copy in `SKILLS`:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\rust" -Target "$env:DEVSKILLS\rust"
```

This makes Codex's personal skills folder, `~/.agents/skills`, and changes nothing if it already exists:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills"
```

This links the skill into it the same way, so Codex loads the same copy:

```powershell
New-Item -ItemType Junction -Path "$HOME\.agents\skills\rust" -Target "$env:DEVSKILLS\rust"
```

</details>

<details>
<summary>Linux directions - expand for commands</summary>

These commands run in bash.

[`install_skill.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/install_skill.py), from the skill-drafting skill, does every step in this section in one run. It needs Python 3.12 or newer and Git. It prints each step as it goes; without `--apply` it prints the plan and changes nothing.

This downloads `install_skill.py` into the current folder:

```sh
curl -fsSLO https://raw.githubusercontent.com/LevyBytes/AI-skill-drafting/HEAD/scripts/install_skill.py
```

This installs the skill: it saves `DEVSKILLS` as `~/dev/SKILLS` in your shell's startup file when it is not saved yet, makes the folders, copies the repository into `SKILLS/rust` and links it into `~/.claude/skills` and `~/.agents/skills`. Open a new terminal afterwards so it has `DEVSKILLS`:

```sh
python3 install_skill.py --repository https://github.com/LevyBytes/AI-SKILL-rust --skills-root ~/dev/SKILLS --apply
```

To run each step yourself instead:

This saves `DEVSKILLS` in `~/.bashrc`, so every terminal opened from now on has it:

```sh
echo 'export DEVSKILLS="$HOME/dev/SKILLS"' >> ~/.bashrc
```

This sets `DEVSKILLS` in the current terminal too, since bash reads `~/.bashrc` only when a terminal starts:

```sh
export DEVSKILLS="$HOME/dev/SKILLS"
```

This makes the `dev` folder in your home folder, and changes nothing if it already exists:

```sh
mkdir -p ~/dev
```

This makes the `SKILLS` folder inside `dev`, at the path `DEVSKILLS` holds:

```sh
mkdir -p "$DEVSKILLS"
```

This copies the skill's repository into a folder of the skill's own name, `rust`, without the repository's `AI-SKILL-` prefix:

```sh
git clone https://github.com/LevyBytes/AI-SKILL-rust "$DEVSKILLS/rust"
```

Linking takes four commands, which make the agents' skills folders and link the skill into them. [`link_skills.py`](https://github.com/LevyBytes/AI-skill-drafting/blob/HEAD/scripts/link_skills.py), from the skill-drafting skill, does all four in one run, and these two commands use it instead.

This copies the skill-drafting skill, which holds the script, into `SKILLS` the same way:

```sh
git clone https://github.com/LevyBytes/AI-skill-drafting "$DEVSKILLS/skill-drafting"
```

This links the skill into `~/.claude/skills` and `~/.agents/skills`, making either folder when it is missing. The script reads the skills folder from `DEVSKILLS`, needs Python 3.12 or newer, and links every skill in `SKILLS` when `--skill` is left out:

```sh
python3 "$DEVSKILLS/skill-drafting/scripts/link_skills.py" --skill rust --apply
```

Without the script, these four commands do the same by hand:

This makes Claude Code's personal skills folder, `~/.claude/skills`, and changes nothing if it already exists:

```sh
mkdir -p ~/.claude/skills
```

This links the skill into it as a symbolic link, so Claude Code loads the copy in `SKILLS`:

```sh
ln -s "$DEVSKILLS/rust" ~/.claude/skills/rust
```

This makes Codex's personal skills folder, `~/.agents/skills`, and changes nothing if it already exists:

```sh
mkdir -p ~/.agents/skills
```

This links the skill into it the same way, so Codex loads the same copy:

```sh
ln -s "$DEVSKILLS/rust" ~/.agents/skills/rust
```

</details>

## Supported agents

This is a standard [Agent Skills](https://agentskills.io/) folder. The shared copy above is linked into both folders in this table, so every agent listed can find it.

| Agent | Loads the skill from | Name for `npx skills add --agent` |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills` | `claude-code` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills` | `codex` |
| [Google Antigravity](https://antigravity.google/docs/skills) app and CLI | `~/.agents/skills` | `antigravity-cli` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills` | `github-copilot` |
| [Cursor](https://cursor.com/docs/skills) | `~/.agents/skills` | `cursor` |
| [Pi](https://pi.dev/docs/latest/skills) | `~/.agents/skills` | `pi` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/HEAD/packages/skill/skill-filesystem/README.md) | `~/.agents/skills` | none of its own; installing for `codex` fills the folder it reads |

The standalone Antigravity IDE is not in the table, because the shared copy does not reach it: it loads skills for your whole account from `~/.gemini/config/skills`. To install it there, add `--agent antigravity --global` to the quick install command.

The skill is used with Claude Code and Codex. For the other agents, the folder comes from each agent's own documentation, and the skill has not been tried in them yet.

## Use

Ask your agent about Rust as usual; it loads the skill when a task matches. You can also call it by name with `/rust` in Claude Code or `$rust` in Codex.

- "The compiler reports E0382 on a value I pass to a function twice. What are my options?"
- "Which `HashMap` entry method inserts a default only when the key is missing?"
- "When are temporaries in a `match` scrutinee dropped, and what changed in the 2024 edition?"
- "Run this project's checks and tell me what fails."

## What's inside

| Questions about | Areas |
| --- | --- |
| Learn and write Rust | [The Rust Programming Language](references/book/INDEX.md) (543), [Rust by Example](references/by-example/INDEX.md) (203), [The Rust Reference](references/language/INDEX.md) (509), [The Rustonomicon](references/unsafe-rust/INDEX.md) (128), [The Rust Edition Guide](references/editions/INDEX.md) (86), [The Rust Style Guide](references/style/INDEX.md) (51) |
| Call the library | [Standard library (`std`)](references/std/INDEX.md) (1,145), [Core library (`core`)](references/core/INDEX.md) (6,187), [Allocation library (`alloc`)](references/alloc/INDEX.md) (709), [`proc_macro` and `test` crates](references/compiler-crates/INDEX.md) (97) |
| Build, check and document | [The Cargo Book](references/cargo/INDEX.md) (623), [Clippy documentation](references/clippy/INDEX.md) (992), [The rustdoc Book](references/rustdoc/INDEX.md) (120), [The rustc Book](references/compiler/INDEX.md) (619), [Compiler error codes](references/error-codes/INDEX.md) (514) |
| Track versions and nightly | [The Rust Unstable Book](references/unstable-features/INDEX.md) (203), [Rust release notes](references/releases/INDEX.md) (306) |
| Work on specialized targets | [The Embedded Rust Book](references/embedded/INDEX.md) (94), [Rust Compiler Development Guide](references/compiler-development/INDEX.md) (741) |
| Run scripts on a project | [Project scripts](references/project-scripts/INDEX.md) |

## Subskills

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

[Standard library (`std`)](references/std/README.md) covers the items std itself defines, among them `fs`, `io`, `net`, `process`, `thread`, `env`, `time`, `sync` and `HashMap`, plus every keyword and built-in attribute, and routes to the modules it re-exports from `core` and `alloc`. 1,145 pages.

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

[Compiler error codes](references/error-codes/README.md) covers every error code the compiler documents, grouped by subject, and the codes it no longer emits. 514 pages.

### The Unstable Book: feature gates and -Z flags

[The Rust Unstable Book](references/unstable-features/README.md) covers nightly language features, library features with the items each one gates, `-Z` compiler flags and compiler environment variables, with tracking issues. 203 pages.

### Release notes: Rust 0.1 to 1.100.1

[Rust release notes](references/releases/README.md) covers language, compiler, library, Cargo and compatibility changes of every release, by year. 306 pages.

### The Embedded Rust Book: no_std on microcontrollers

[The Embedded Rust Book](references/embedded/README.md) covers hardware setup, QEMU, memory-mapped registers, HALs, exceptions and interrupts, static guarantees, concurrency, C interoperability and design patterns. 94 pages.

### The rustc development guide: working on the compiler

[Rust Compiler Development Guide](references/compiler-development/README.md) covers building, testing, debugging and contributing to `rustc`, bootstrapping, queries, the AST, HIR, THIR and MIR, type checking, trait solving, borrow checking, code generation and debug information. 741 pages.

### Project scripts: checks, edits, dependency source, test proof and cleanup

[Project scripts](references/project-scripts/README.md) holds five Python scripts: `rust_check.py` runs a project's checks and prints one short result; `apply_edits.py` replaces exact text in several files or in none; `crate_source.py` opens a dependency in the version the project uses; `revert_check.py` shows that a test fails without its fix; `clean_builds.py` lists what builds left on the disk and deletes the parts you choose, with every file named and any key to stop it.

## Version limits

The pages describe Rust 1.100.1 (November 2026). Each API entry keeps its "Stable since" version or feature gate, so an answer can be checked against an older toolchain. Crates outside the Rust release, such as `serde` or `tokio`, have no pages here; `crate_source.py` opens their source in the version a project uses. The scripts need Python 3.10 or newer.

## When agents load this skill

Use when writing, reviewing, debugging or learning Rust 1.100: ownership, borrowing, lifetimes, traits, generics, closures, async, macros, modules or `unsafe`; std, core and alloc APIs, `no_std` and SIMD intrinsics; exact language and layout rules; Cargo manifests, dependencies, features, workspaces, build scripts and commands; `rustc` options, lints, target triples and compiler errors such as E0382, E0277 or E0499; Clippy lints, rustfmt style, rustdoc and doctests; editions and migration; nightly features and `-Z` flags; FFI, embedded microcontrollers, procedural macros, release history, or work on the compiler itself; or when running a project's format, Clippy and test checks, making exact edits in several files, reading a dependency's source, or clearing old build output that fills the disk. Not for documentation of third-party crates on docs.rs.

## The work behind the references

The books, API documentation, error codes and release notes come from the source archive of Rust 1.100.1 and keep the authors' wording and code. The work here is structure: one file for each topic or subtopic, at most 100 lines long, methods filed under their type by what they do, one page for a method that many number types share, long examples moved to source files, links resolved between pages, and a trigger for every page. Every paragraph, list item, table cell and code block of the books was compared with its upstream source, and the library pages with the official HTML of the same release. [Source provenance](references/source-provenance.md) lists the sources and every kind of change.

## Contributing

Pull requests are accepted from approved contributors only. To propose a fix or a feature, first open an issue that describes the change your pull request would make, such as a page that differs from the Rust 1.100.1 documentation or an index entry that leads to the wrong page, and the official page it should match. The maintainer reviews the issue and your GitHub account, then approves or declines. New maintainers are approved the same way. See [CONTRIBUTING](.github/CONTRIBUTING.md).

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
