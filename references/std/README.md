# std: files, networking, processes, threads and collections

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 1,144 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers the items std itself defines, among them `fs`, `io`, `net`, `process`, `thread`, `env`, `time`, `sync` and `HashMap`, plus every keyword and built-in attribute, and routes to the modules it re-exports from `core` and `alloc`.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Area | Pages | Covers |
| --- | ---: | --- |
| [Files](fs/INDEX.md), [paths](path/INDEX.md) | 150 | Reading, writing, creating, listing, copying, moving, locking and removing files, and building, comparing and printing paths |
| [Input and output](io/INDEX.md) | 31 | Standard input, output and error, pipes, readers and writers |
| [Networking](net/INDEX.md) | 52 | TCP, UDP and host name lookup |
| [Processes](process/INDEX.md), [environment](env/INDEX.md) | 75 | Starting programs, exchanging data with them, exit status, environment variables, arguments and folders |
| [Threads](thread/INDEX.md), [synchronization](sync/INDEX.md), [async tasks](task-module.md) | 219 | Starting, joining and parking threads, thread-local data, locks, channels, condition variables, barriers and one-time initialization |
| [Collections](collections/INDEX.md), [hashing](hash-module.md) | 106 | Choosing a collection, the cost of its operations, `HashMap`, `HashSet` and hashable types |
| [Time](time/INDEX.md), [random numbers](random/INDEX.md) | 19 | Elapsed time, the system clock, timestamps, and random bytes on nightly |
| [Platform APIs](os/INDEX.md) | 239 | Descriptors and handles, file modes, signals, Unix sockets and process flags |
| [C and platform strings](ffi/INDEX.md), [byte strings](bstr-module.md), [ASCII](ascii-module.md), [`AsciiExt`](ascii-ext-trait/INDEX.md) | 49 | `CString`, `CStr`, `OsString`, `OsStr`, `ByteStr` and ASCII operations |
| [Errors](error/INDEX.md), [panics](panic/INDEX.md), [backtraces](backtrace/INDEX.md), [allocation](alloc/INDEX.md) | 30 | `Result` or a panic, `expect` messages, catching panics, panic hooks, stack traces and allocation failure |
| [Floating-point methods](primitive-types/INDEX.md), [constants](float-constant-modules.md), [`std::num`](num-module.md), [`StdFloat`](std-float-trait/INDEX.md) | 67 | `sqrt`, `powf`, `sin`, `exp` and other methods from the platform's math library, for single numbers and SIMD vectors |
| [Keywords](keywords/INDEX.md), [attributes](attributes/INDEX.md), [macros](macros/INDEX.md) | 69 | The meaning of every keyword and built-in attribute with an example, and printing, debugging and panicking macros |
| [Vendor intrinsics](arch/INDEX.md), [CPU feature macros](cpu-feature-detection-macros/INDEX.md), [`std_detect`](std-detect-crate.md), [portable SIMD](simd-module.md) | 26 | Processor intrinsics, and finding out at run time which CPU features a program can use |
| [Preludes](prelude-module.md), [edition preludes](edition-preludes.md), [re-exported modules](reexported-modules.md) | 2 | The names in scope without `use`, and the modules documented under `core` and `alloc` |
| [Automatic differentiation](autodiff/INDEX.md), [GPU offloading](offload-module.md), [nightly macro modules](macro-export-modules.md) | 5 | Nightly modules for derivatives, GPU kernels and exported macros |
| [About the library](std-crate-and-what-its-documentation-contains.md), [tour](tour-of-the-standard-library.md), [reading the documentation](how-to-read-this-documentation.md), [use around `main`](use-before-and-after-main.md), [contributing](contributing-changes-to-the-documentation.md) | 5 | What the library offers, how its documentation is organized, and calls before `main` starts or after it ends |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The reference pages copy the text and code of the [official documentation](https://doc.rust-lang.org/1.100.1/std/) and arrange it by subject, as [source provenance](../source-provenance.md) records. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
