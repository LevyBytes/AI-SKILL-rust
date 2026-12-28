# core: primitives, Option, Result, iterators and SIMD intrinsics

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 6,187 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers primitive types and their methods, `Option`, `Result`, iterators, slices, strings, formatting, operators, pointers, cells, atomics, `mem`, `ptr` and the vendor intrinsics of `core::arch`.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Primitive types](primitive-types/INDEX.md), [`std::primitive`](primitive-module.md) | 820 | The methods of integers, floats, `bool`, `char`, `str`, slices, arrays and pointers |
| [`Option`](option/INDEX.md), [`Result`](result/INDEX.md), [errors](error/INDEX.md) | 99 | Optional values, recoverable errors, combinators and the `Error` trait |
| [Iterators](iter/INDEX.md), [async iterators](async-iter/INDEX.md) | 144 | Looping over, transforming, collecting and creating sequences, and the unstable async iterator support |
| [Slices](slice/INDEX.md), [strings](str/INDEX.md), [arrays](array/INDEX.md), [characters](char/INDEX.md), [ASCII characters](ascii-char-enum/INDEX.md), [ASCII escapes](ascii-module.md), [byte strings](byte-str-struct/INDEX.md) | 122 | Iterator types, patterns, conversions and errors behind slices, strings, arrays and characters |
| [Formatting](fmt/INDEX.md) | 65 | The formatting traits, `Formatter` and the debug builders |
| [Comparison](cmp/INDEX.md), [hashing](hash/INDEX.md), [cloning](clone/INDEX.md), [defaults](default-trait/INDEX.md), [the `Default` derive](default-module.md) | 70 | Equality, ordering, `min` and `max`, `Hash`, `Hasher`, `Clone` and `Default` |
| [Conversions](convert/INDEX.md), [the `From` derive](from-module.md), [`Borrow`](borrow-trait/INDEX.md), [`BorrowMut`](borrow-module.md), [runtime types](any/INDEX.md) | 50 | `From`, `Into`, `TryFrom`, `AsRef`, `AsMut`, `Borrow`, `Any` and `TypeId` |
| [Operators](ops/INDEX.md), [ranges](range/INDEX.md), [indexing](index-module.md) | 144 | Operator traits, `Drop`, `Deref`, closure traits and the range types |
| [Marker traits](marker/INDEX.md), [pinning](pin/INDEX.md), [field types](field-module.md), [pattern types](pat-module.md) | 71 | `Copy`, `Send`, `Sync`, `Sized`, `PhantomData`, `Pin` and unstable type support |
| [Memory](mem/INDEX.md), [pointers](ptr/INDEX.md), [allocation](alloc/INDEX.md), [cells](cell/INDEX.md) | 249 | Swapping, measuring and reinterpreting values, uninitialized memory, raw pointers, allocators, `Layout` and interior mutability |
| [Atomics](sync/INDEX.md), [futures](future/INDEX.md), [async tasks](task/INDEX.md) | 130 | Atomic types, memory ordering, `Future`, `Poll`, `Context` and `Waker` |
| [Numbers](num/INDEX.md), [`f32`](f32/INDEX.md), [`f64`](f64/INDEX.md), [`f16`](f16-module.md), [`f128`](f128-module.md), [`f16` constants](f16-consts/INDEX.md), [`f128` constants](f128-consts/INDEX.md), [old integer constants](deprecated-integer-module-constants.md) | 266 | `NonZero`, `Wrapping`, `Saturating`, parsing errors and mathematical constants |
| [Vendor intrinsics](arch/INDEX.md) | 3,405 | Processor intrinsics by architecture, with their vector types and target features |
| [Portable SIMD](simd/INDEX.md) | 120 | Vectors of numbers that compile for every target |
| [Compiler intrinsics](intrinsics/INDEX.md), [hints](hint/INDEX.md) | 167 | The compiler's own functions with their safety rules and stable replacements, and hints to the compiler and processor |
| [Input and output](io/INDEX.md), [network addresses](net/INDEX.md), [durations](duration-struct/INDEX.md) | 163 | `Write`, `Seek`, `Cursor`, IP and socket addresses, and `Duration` |
| [C types](ffi/INDEX.md), [platform items](os/INDEX.md) | 27 | C integer types, C strings, variadic arguments, Darwin and Objective-C |
| [Macros](macros/INDEX.md), [preludes](prelude/INDEX.md), [the `core` crate](core-crate.md) | 40 | Assertion, panic and compile-time macros, the names each edition imports, and using `core` alone |
| [Panics](panic/INDEX.md), [panic entry points](panicking/INDEX.md), [aborting](process-module.md) | 21 | `PanicInfo`, `Location`, unwind safety and immediate aborts |
| [Automatic differentiation](autodiff/INDEX.md), [GPU offloading](offload/INDEX.md), [contracts](contracts-module.md), [random values](random-module.md), [profiling](profiling-module.md), [checks for undefined behavior](ub-checks-module.md), [unsafe binders](unsafe-binder-module.md), [view types](view-module.md) | 14 | Unstable modules for derivatives, GPU kernels, contracts, random values, profiling and compiler internals |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/core/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
