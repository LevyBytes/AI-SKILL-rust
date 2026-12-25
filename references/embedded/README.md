# The Embedded Rust Book: no_std on microcontrollers

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 94 reference pages. It covers hardware setup, QEMU, memory-mapped registers, HALs, exceptions and interrupts, static guarantees, concurrency, C interoperability and design patterns. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

The prose and images come from The Embedded Rust Book of the Rust Embedded Resources team and are licensed under CC BY-SA 4.0, unlike the rest of this skill.

## What's inside

| Starting point | Used when |
| --- | --- |
| [Introduction and setup](introduction/INDEX.md) | Preparing a machine and board for embedded Rust, or asking what `no_std` and the tools are for. 14 pages. |
| [Getting Started](getting-started/INDEX.md) | Writing, building, emulating, flashing and debugging a first microcontroller program, then registers, panics and interrupts. 27 pages. |
| [Peripherals](peripherals/INDEX.md) | Accessing memory-mapped hardware safely: register structs, volatile reads and one owner per peripheral. 8 pages. |
| [Static Guarantees](static-guarantees/INDEX.md) | The compiler should refuse wrong pin or peripheral configurations through types. 5 pages. |
| [Concurrency on microcontrollers](concurrency/INDEX.md) | Main code and interrupt handlers share data, or choosing between critical sections, atomics, mutexes and frameworks. 10 pages. |
| [Collections without the standard library](collections/INDEX.md) | A `no_std` program needs vectors, strings or maps. 3 pages. |
| [HAL Design Patterns](design-patterns/INDEX.md) | Writing or reviewing a hardware abstraction layer crate. 6 pages. |
| [Tips for embedded C developers](tips-for-embedded-c-developers/INDEX.md) | Bringing C habits such as `#ifdef`, macros, `volatile` or packed structs to Rust. 10 pages. |
| [Interoperability with C](interoperability/INDEX.md) | An embedded project mixes C or C++ with Rust in either direction. 5 pages. |
| [Optimization and math on embedded targets](optimization-and-math/INDEX.md) | Choosing optimization levels for size or speed, or calling math functions without `std`. 4 pages. |

## When agents load this subskill

Open when programming a microcontroller with `no_std`: peripherals, HALs, interrupts, static guarantees or C interoperability.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/embedded-book/) when dealing with defects or issues that may come up from interpreting this skill's references.

This area is licensed under **CC BY-SA 4.0**; see [the license](https://creativecommons.org/licenses/by-sa/4.0/) and [NOTICE](../../NOTICE). Its code samples are also available under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
