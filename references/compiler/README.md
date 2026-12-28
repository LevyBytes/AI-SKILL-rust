# The rustc Book: options, lints, targets, PGO and coverage

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 619 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers command-line and codegen options, every built-in lint with its example and explanation, `cfg` checking, target tiers and platform pages, PGO, coverage, LTO, exploit mitigations and symbol mangling.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Command-line arguments](command-line-arguments/INDEX.md), [what `rustc` is](what-is-rustc.md) | 36 | Inputs, outputs, linking, lints, diagnostics, `-C` codegen options and `--print` |
| [Lints and lint levels](lints/INDEX.md), [every built-in lint](lint-list/INDEX.md) | 267 | Levels, attributes, flags, precedence, groups and caps, and each lint with its example and explanation |
| [Targets](targets/INDEX.md), [platform support](platform-support/INDEX.md) | 237 | Target tiers, requirements and maintainers, building and testing for a target, and custom targets |
| [Conditional configuration checks](checking-conditional-configurations/INDEX.md) | 5 | `--check-cfg` and declaring the `cfg` names and values a build uses |
| [Profile-guided optimization](profile-guided-optimization/INDEX.md), [linker-plugin LTO](linker-plugin-based-lto/INDEX.md) | 12 | Optimizing with data from a typical run, and across Rust, C, C++ and Fortran at link time |
| [Code coverage](instrumentation-based-code-coverage/INDEX.md), [tests](tests/INDEX.md) | 13 | `-C instrument-coverage` with `llvm-profdata` and `llvm-cov`, and the options of the test harness |
| [Exploit mitigations](exploit-mitigations/INDEX.md) | 14 | PIE, RELRO, stack probes, overflow checks, CFI and shadow stacks |
| [Symbol mangling](symbol-mangling/INDEX.md) | 25 | Reading, demangling and controlling symbol names in a binary |
| [JSON output](json-output/INDEX.md) | 5 | Diagnostics, artifacts, future-incompatibility reports, unused dependencies and section timings for tools |
| [Source path remapping](remap-source-paths/INDEX.md), [jobserver](jobserver.md), [contributing](contributing-to-rustc.md) | 5 | Reproducible builds free of local folder names, limiting compiler threads, and where the book is maintained |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/rustc/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
