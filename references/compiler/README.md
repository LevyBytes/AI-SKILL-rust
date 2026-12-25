# The rustc Book: options, lints, targets, PGO and coverage

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 619 reference pages. It covers command-line and codegen options, every built-in lint with its example and explanation, `cfg` checking, target tiers and platform pages, PGO, coverage, LTO, exploit mitigations and symbol mangling. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Every built-in lint](lint-list/INDEX.md) | `rustc` prints a lint name and its cause, default level or fix is needed. 257 pages. |
| [Platform support](platform-support/INDEX.md) | Checking a target triple's tier, requirements or maintainers, or how to build, test and link C code for it. 234 pages. |
| [Command-line arguments of `rustc`](command-line-arguments/INDEX.md) | Choosing or reading a flag passed to `rustc`, in `RUSTFLAGS` or by Cargo: inputs, outputs, linking, lints, diagnostics, `-C` codegen and `--print` options. 35 pages. |
| [Symbol Mangling](symbol-mangling/INDEX.md) | Reading, demangling or controlling symbol names such as `_RNvCs1234_7mycrate3foo` in a binary. 25 pages. |
| [Exploit Mitigations](exploit-mitigations/INDEX.md) | Hardening a Rust binary or checking which protections `rustc` applies: PIE, RELRO, stack probes, overflow checks, CFI and shadow stacks. 14 pages. |
| [Lints and lint levels](lints/INDEX.md) | Setting how strictly `rustc` treats warnings: levels, attributes, flags, precedence, groups and caps. 10 pages. |
| [Instrumentation-based Code Coverage](instrumentation-based-code-coverage/INDEX.md) | Measuring which Rust code or tests run, with `-C instrument-coverage`, `llvm-profdata` and `llvm-cov`. 8 pages. |
| [Profile-guided Optimization](profile-guided-optimization/INDEX.md) | A program should be optimized with data from a typical run, by instrumentation or by sampling with `perf`. 6 pages. |
| [Linker-plugin-based LTO](linker-plugin-based-lto/INDEX.md) | Optimizing across Rust and C, C++ or Fortran code at link time. 6 pages. |
| [JSON Output](json-output/INDEX.md) | A tool parses `rustc --error-format=json`: diagnostics, artifacts, future-incompatibility, unused dependencies or section timings. 5 pages. |
| [Tests: the libtest harness](tests/INDEX.md) | Running or writing Rust tests and the options after `cargo test --` matter. 5 pages. |
| [Checking conditional configurations with `--check-cfg`](checking-conditional-configurations/INDEX.md) | `rustc` or Cargo reports an unexpected `cfg` name or value, or when a build must declare the `cfg` names it uses. 5 pages. |

## When agents load this subskill

Open when a `rustc` option, warning, lint name, target triple, platform requirement, PGO, LTO or coverage setup is in question.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/rustc/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
