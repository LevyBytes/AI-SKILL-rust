# core: primitives, Option, Result, iterators and SIMD intrinsics

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 6,187 reference pages. It covers primitive types and their methods, `Option`, `Result`, iterators, slices, strings, formatting, operators, pointers, cells, atomics, `mem`, `ptr` and the vendor intrinsics of `core::arch`. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Vendor intrinsics by architecture](arch/INDEX.md) | Code calls a processor intrinsic from `core::arch` or `std::arch`, or needs the vector types and target features it depends on. 3,405 pages. |
| [Primitive types](primitive-types/INDEX.md) | Calling a method on `i32`, `f64`, `bool`, `char`, `str`, a slice, array, pointer or another built-in type. 819 pages. |
| [`std::num` module: `NonZero`, `Wrapping`, `Saturating` and number errors](num/INDEX.md) | An integer must not be zero, arithmetic should wrap or saturate by type, or a number fails to parse. 209 pages. |
| [`core::intrinsics` module: compiler intrinsics](intrinsics/INDEX.md) | Standard library source calls an intrinsic, or its safety rules or stable replacement must be found. 148 pages. |
| [`std::iter` module: iterators](iter/INDEX.md) | A sequence is looped over, transformed, collected or created, or a type should become an iterator. 136 pages. |
| [`core::simd` module: portable SIMD](simd/INDEX.md) | Vectors of numbers should be computed in parallel on every target, without vendor intrinsics. 120 pages. |
| [`std::ops` module: operators, `Drop`, `Deref`, closures and ranges](ops/INDEX.md) | An operator, dereference, destructor, closure trait or range type is implemented or explained. 107 pages. |
| [`core::sync` module: atomic types and `SyncView`](sync/INDEX.md) | Threads share a counter, flag or pointer through atomics, or memory ordering must be chosen. 93 pages. |
| [`std::mem` module](mem/INDEX.md) | A value is swapped, taken, measured, forgotten or reinterpreted, or memory starts uninitialized. 87 pages. |
| [`std::net` address types](net/INDEX.md) | IP addresses or socket addresses are parsed, built or classified. 77 pages. |
| [`std::ptr` module](ptr/INDEX.md) | Unsafe code creates, reads, writes, compares or converts raw pointers. 69 pages. |
| [`std::cell` module: interior mutability](cell/INDEX.md) | Data must change behind a shared reference without a lock. 67 pages. |

## When agents load this subskill

Open when using primitives, slices, strings, `Option`, `Result`, iterators, formatting, pointers, atomics, SIMD or vendor intrinsics, with or without `std`.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/core/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
