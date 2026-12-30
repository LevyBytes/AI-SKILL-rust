# alloc: Vec, String, Box, Rc, Arc and ordered collections

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 709 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque`, `BinaryHeap`, `LinkedList` and allocation.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [`Vec`](vec/INDEX.md), [`vec!`](vec-macro.md) | 79 | The growable array: adding, removing, draining, splicing and iterating by value |
| [`String`](string/INDEX.md), [`str` methods that allocate](str/INDEX.md), [`format!`](format-macro.md) | 67 | Owned UTF-8 text, changing case, replacing and repeating text, and building strings from values |
| [Collections](collections/INDEX.md) | 243 | `VecDeque`, `BTreeMap`, `BTreeSet`, `BinaryHeap` and `LinkedList`, and allocation errors with `TryReserveError` |
| [`Box`](boxed/INDEX.md) | 51 | Owning a value on the heap, `ThinBox`, and the layout and aliasing rules of `Box` |
| [`Rc`](rc/INDEX.md), [`Arc`](sync/INDEX.md) | 138 | Shared ownership within one thread and across threads, with `Weak`, `UniqueRc` and `UniqueArc` |
| [`Cow`](cow-enum/INDEX.md), [`ToOwned`](borrow-module-and-to-owned.md) | 13 | Clone-on-write values, and making owned data from borrowed data |
| [Slice methods that allocate](slice/INDEX.md) | 12 | Stable sorting, copying into a vector, repeating, joining and concatenating |
| [Format strings](fmt/INDEX.md) | 12 | The `{}` syntax of `format!`, `println!` and `write!`: arguments, width, precision, flags and traits |
| [Readers and writers](io/INDEX.md) | 56 | `Read`, `BufRead`, buffered input and output, reading lines and `io::Error` |
| [C strings](ffi-c-str/INDEX.md), [`alloc::ffi`](ffi-module-and-c-strings.md) | 21 | `CString`, its conversions and errors, and passing text between Rust and C |
| [Byte strings](bstr/INDEX.md), [async wakers](task/INDEX.md) | 9 | `ByteString` for text that is mostly UTF-8, and `Wake`, `LocalWake` and waker functions |
| [Allocation functions](allocation/INDEX.md), [the `alloc` crate](alloc-crate.md), [intrinsics](intrinsics-module.md) | 8 | The global allocator, allocation failure, and using `alloc` in `no_std` code |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/alloc/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
