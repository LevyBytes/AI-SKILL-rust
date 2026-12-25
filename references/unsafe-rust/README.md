# The Rustonomicon: unsafe Rust and FFI

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 128 reference pages. It covers data layout, aliasing, variance, drop check, transmutes, uninitialized memory, unwinding, `Send` and `Sync`, atomics, FFI, and building `Vec`, `Arc` and `Mutex` from scratch. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Meet Safe and Unsafe](meet-safe-and-unsafe/INDEX.md) | Asking what `unsafe` means, which actions count as undefined behavior, or how a module keeps unsafe code sound. 6 pages. |
| [Data Representation in Rust](data-layout/INDEX.md) | Needing a type's size, alignment, padding or enum layout, or choosing a `repr` attribute. 12 pages. |
| [Ownership and Lifetimes](ownership/INDEX.md) | Needing the exact rules of aliasing, lifetimes, variance, drop checking or `PhantomData`. 30 pages. |
| [Type Conversions](type-conversions/INDEX.md) | Converting types by coercion, the dot operator, `as` or `transmute`. 6 pages. |
| [Working With Uninitialized Memory](uninitialized-memory/INDEX.md) | Initializing variables late, writing arrays through `MaybeUninit`, or asking when a value is dropped. 5 pages. |
| [Ownership Based Resource Management (OBRM)](ownership-based-resource-management/INDEX.md) | Writing constructors, destructors or proxy types, or a leaked value must stay harmless. 7 pages. |
| [Unwinding](unwinding/INDEX.md) | Unsafe code may panic halfway, or asking what a panic leaves behind. 5 pages. |
| [Concurrency and Parallelism](concurrency/INDEX.md) | Implementing `Send` and `Sync` by hand, choosing atomic orderings, or telling data races from race conditions. 9 pages. |
| [Example: Implementing Vec](implementing-vec/INDEX.md) | Writing a growable array from raw allocation, with iterators, `Drain` and zero-sized types. 16 pages. |
| [Implementing Arc and Mutex](implementing-arc-and-mutex/INDEX.md) | Writing an atomically reference-counted pointer, with its clone, drop and memory orderings. 10 pages. |
| [Foreign Function Interface](ffi/INDEX.md) | Calling C from Rust or Rust from C, handling callbacks, linking, nullable pointers, unwinding or opaque types. 19 pages. |

## When agents load this subskill

Open when writing or reviewing `unsafe` code: aliasing, variance, drop check, uninitialized memory, `Send` and `Sync`, FFI or a hand-written `Vec` and `Arc`.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/nomicon/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
