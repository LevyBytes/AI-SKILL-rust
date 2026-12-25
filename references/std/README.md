# std: files, networking, processes, threads and collections

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 1,145 reference pages. It covers the items std itself defines, among them `fs`, `io`, `net`, `process`, `thread`, `env`, `time`, `sync` and `HashMap`, plus every keyword and built-in attribute, and routes to the modules it re-exports from `core` and `alloc`. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [`std::os` module](os/INDEX.md) | Code needs what only one operating system offers: raw descriptors and handles, file modes, signals, Unix sockets or process flags. 239 pages. |
| [`std::sync` module](sync/INDEX.md) | Threads share data or pass messages: locks, channels, condition variables, barriers and one-time initialization. 173 pages. |
| [`std::collections` module](collections/INDEX.md) | Choosing a collection, comparing the cost of its operations, or using `HashMap` and `HashSet`. 105 pages. |
| [`std::fs` module](fs/INDEX.md) | Files or directories must be read, written, created, listed, copied, moved, locked or removed. 83 pages. |
| [`std::path` module](path/INDEX.md) | A file path must be built, taken apart, compared, made absolute or printed. 67 pages. |
| [Methods std adds to primitive types](primitive-types/INDEX.md) | Calling a floating-point method that needs the platform's math library, such as `sqrt`, `powf`, `sin` or `exp`. 61 pages. |
| [`std::process` module](process/INDEX.md) | A program starts another program, exchanges data with it, reads its exit status, or ends itself. 54 pages. |
| [`std::net` module](net/INDEX.md) | A program talks over TCP or UDP, or resolves a host name. 52 pages. |
| [Rust keywords](keywords/INDEX.md) | A keyword such as `dyn`, `impl`, `move`, `ref`, `unsafe` or `where` needs its meaning and an example. 45 pages. |
| [`std::thread` module](thread/INDEX.md) | Starting, joining, naming, pausing or parking threads, or keeping data for each thread. 45 pages. |
| [`std::ffi` module](ffi/INDEX.md) | Strings cross into C or the operating system, through `CString`, `CStr`, `OsString` or `OsStr`. 42 pages. |
| [`std::io` module](io/INDEX.md) | A program reads standard input, writes standard output or error, passes data through a pipe, or needs the ideas behind readers and writers. 31 pages. |

## When agents load this subskill

Open when calling APIs that need an operating system: files, sockets, processes, threads, environment, time, `HashMap` or `Mutex`, or when looking up a keyword or attribute.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/std/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
