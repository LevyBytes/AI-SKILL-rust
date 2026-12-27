# Rust reference areas

## Learn and write Rust

- Open when learning a Rust concept from its explanation: ownership, traits, lifetimes, closures, async, modules, testing or the book's projects. [The Rust Programming Language](book/INDEX.md).
- Open when a short runnable program shows the answer faster than prose: formatting, matching, conversions, error handling or macros. [Rust by Example](by-example/INDEX.md).
- Open when exact language rules decide the question: syntax, grammar, type layout, temporaries and drop order, name resolution, attributes or const evaluation. [The Rust Reference](language/INDEX.md).
- Open when writing or reviewing `unsafe` code: aliasing, variance, drop check, uninitialized memory, `Send` and `Sync`, FFI or a hand-written `Vec` and `Arc`. [The Rustonomicon](unsafe-rust/INDEX.md).
- Open when choosing an edition or migrating a crate to 2018, 2021 or 2024. [The Rust Edition Guide](editions/INDEX.md).
- Open when formatting Rust source or `Cargo.toml` by hand, or when checking what `rustfmt` produces and why. [The Rust Style Guide](style/INDEX.md).

## Call the library

- Open when calling APIs that need an operating system: files, sockets, processes, threads, environment, time, `HashMap` or `Mutex`, or when looking up a keyword or attribute. [Standard library (`std`)](std/INDEX.md).
- Open when using primitives, slices, strings, `Option`, `Result`, iterators, formatting, pointers, atomics, SIMD or vendor intrinsics, with or without `std`. [Core library (`core`)](core/INDEX.md).
- Open when using `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque` or `format!`. [Allocation library (`alloc`)](alloc/INDEX.md).
- Open when a procedural macro handles `TokenStream`, `Span` or `Literal`, or when nightly benchmarks use `Bencher`. [`proc_macro` and `test` crates](compiler-crates/INDEX.md).

## Build, check and document

- Open when a `Cargo.toml`, dependency, feature, workspace, profile, build script, registry or `cargo` subcommand is involved. [The Cargo Book](cargo/INDEX.md).
- Open when running or configuring Clippy, or when writing a Clippy lint. [Clippy documentation](clippy/INDEX.md).
- Open when writing doc comments, doctests or intra-doc links, or when running `rustdoc`. [The rustdoc Book](rustdoc/INDEX.md).
- Open when a `rustc` option, warning, lint name, target triple, platform requirement, PGO, LTO or coverage setup is in question. [The rustc Book](compiler/INDEX.md).
- Open when a diagnostic carries a code such as E0382 or E0277 and needs its cause, example and fix. [Compiler error codes](error-codes/INDEX.md).

## Track versions and nightly

- Open when nightly code names a `#![feature(...)]` gate or a `-Z` flag. [The Rust Unstable Book](unstable-features/INDEX.md).
- Open when finding the version that stabilized, changed or removed something, from 0.1 to 1.100.1. [Rust release notes](releases/INDEX.md).

## Work on specialized targets

- Open when programming a microcontroller with `no_std`: peripherals, HALs, interrupts, static guarantees or C interoperability. [The Embedded Rust Book](embedded/INDEX.md).
- Open when building, testing, debugging or contributing to `rustc` itself: queries, HIR, MIR, the trait solver, borrow checker or bootstrap. [Rust Compiler Development Guide](compiler-development/INDEX.md).

## Run scripts on a project

- Open when a script can do a chore on a Rust project: check rounds, exact edits, looking into a dependency, testing a test, or clearing old build output. [Project scripts](project-scripts/INDEX.md).

## Look across areas

- Open when checking which upstream files, commits and licenses the pages come from. [Source provenance](source-provenance.md).
- Open when choosing an area by its trigger summary. [Topic catalog](topics.json).
