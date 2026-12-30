# The Embedded Rust Book: no_std on microcontrollers

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 94 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers hardware setup, QEMU, memory-mapped registers, HALs, exceptions and interrupts, static guarantees, concurrency, C interoperability and design patterns.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Introduction and setup](introduction/INDEX.md) | 14 | The hardware, `no_std`, and installing the tools |
| [Getting started](getting-started/INDEX.md) | 27 | Writing, emulating, flashing and debugging a first program, then registers, panics and interrupts |
| [Peripherals](peripherals/INDEX.md), [static guarantees](static-guarantees/INDEX.md) | 13 | Memory-mapped registers, volatile access, one owner per peripheral, and pin states checked by types |
| [Concurrency](concurrency/INDEX.md) | 10 | Data shared with interrupt handlers: critical sections, atomics, mutexes and frameworks |
| [Collections](collections/INDEX.md), [optimization and math](optimization-and-math/INDEX.md) | 7 | Vectors, strings and maps in `no_std` programs, optimizing for size or speed, and math functions |
| [HAL design patterns](design-patterns/INDEX.md), [portability](portability.md) | 7 | Hardware abstraction layer crates, and drivers that run on several vendors' microcontrollers |
| [Tips for C developers](tips-for-embedded-c-developers/INDEX.md), [interoperability with C](interoperability/INDEX.md) | 15 | What replaces `#ifdef`, macros, `volatile` and packed structs, and mixing C or C++ with Rust |
| [Glossary](appendix-a-glossary.md) | 1 | BSP, PAC, SVD, USART and other abbreviations |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/embedded-book/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

This area is licensed under **CC BY-SA 4.0**; see [the license](https://creativecommons.org/licenses/by-sa/4.0/) and [NOTICE](../../NOTICE). Its code samples are also available under **Apache-2.0**; see [LICENSE-APACHE](../../LICENSE-APACHE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
