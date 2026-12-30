# The Rustonomicon: unsafe Rust and FFI

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 128 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers data layout, aliasing, variance, drop check, transmutes, uninitialized memory, unwinding, `Send` and `Sync`, atomics, FFI, and building `Vec`, `Arc` and `Mutex` from scratch.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Safe and unsafe](meet-safe-and-unsafe/INDEX.md), [about the Rustonomicon](the-rustonomicon.md) | 7 | What `unsafe` means, undefined behavior, and keeping unsafe code sound within a module |
| [Data layout](data-layout/INDEX.md) | 12 | Size, alignment, padding, enum layout and `repr` attributes |
| [Ownership and lifetimes](ownership/INDEX.md) | 30 | Aliasing, lifetimes, variance, drop checking and `PhantomData` |
| [Type conversions](type-conversions/INDEX.md) | 6 | Coercions, the dot operator, `as` and `transmute` |
| [Uninitialized memory](uninitialized-memory/INDEX.md) | 5 | Late initialization, `MaybeUninit` arrays and drop flags |
| [Resource management](ownership-based-resource-management/INDEX.md) | 7 | Constructors, destructors, proxy types and leaked values |
| [Unwinding](unwinding/INDEX.md) | 5 | Exception safety in unsafe code and what a panic leaves behind |
| [Concurrency](concurrency/INDEX.md) | 9 | `Send` and `Sync`, atomic orderings, data races and race conditions |
| [Implementing `Vec`](implementing-vec/INDEX.md) | 16 | A growable array from raw allocation, with iterators, `Drain` and zero-sized types |
| [Implementing `Arc` and `Mutex`](implementing-arc-and-mutex/INDEX.md) | 10 | An atomically reference-counted pointer, with its clone, drop and memory orderings |
| [Foreign function interface](ffi/INDEX.md) | 19 | Calls between C and Rust, callbacks, linking, nullable pointers, unwinding and opaque types |
| [Code beneath `std`](beneath-std.md), [panic handler](panic-handler.md) | 2 | `#![no_std]` programs with their own entry point and panic behavior |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/nomicon/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
