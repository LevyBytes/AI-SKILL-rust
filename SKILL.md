---
name: rust
description: "Use when writing, reviewing, debugging or learning Rust 1.100: ownership, borrowing, lifetimes, traits, generics, closures, async, macros, modules or `unsafe`; std, core and alloc APIs, `no_std` and SIMD intrinsics; exact language and layout rules; Cargo manifests, dependencies, features, workspaces, build scripts and commands; `rustc` options, lints, target triples and compiler errors such as E0382, E0277 or E0499; Clippy lints, rustfmt style, rustdoc and doctests; editions and migration; nightly features and `-Z` flags; FFI, embedded microcontrollers, procedural macros, release history, or work on the compiler itself; or when running a project's format, Clippy and test checks, making exact edits in several files, reading a dependency's source, or clearing old build output that fills the disk. Not for documentation of third-party crates on docs.rs."
license: MIT OR Apache-2.0
metadata:
  skill-type: "collection"
  last-updated: "2026-12-28"
---

# Context Router

Pages copy the official documentation of Rust 1.100.1 word for word, except those about the skill's own scripts. In a `rust` example, lines starting with `# ` are setup that the published docs hide, and labels such as `compile_fail` or `no_run` say how upstream tests it. Folder and file names follow item names, so a search for `hash-map` or `e0382` in file names, or for a method name in file names or `topics.json` files, leads straight to a page.

**Run scripts on a project**

- Open when checking a project's format, lints, build, tests or documentation, on Windows, Linux or in WSL, or when finding a test that fails now and then. [Check rounds with `rust_check.py`](references/project-scripts/check-rounds.md).
- Open when one change touches several places or files and each old text is known exactly. [Exact edits in several files with `apply_edits.py`](references/project-scripts/exact-text-edits.md).
- Open when the answer is in a dependency's code: a signature, an edge case or a feature, in the version the project uses. [A dependency's source with `crate_source.py`](references/project-scripts/dependency-source.md).
- Open when a fix has a test and it is not shown yet that the test fails without the fix. [Show that a test guards a fix with `revert_check.py`](references/project-scripts/test-that-guards-a-fix.md).
- Open when Rust build folders fill the disk, or when old `target` folders should be found, measured and cleared: debug, release, any profile, documentation or only the incremental caches. [Find old build output with `clean_builds.py`](references/project-scripts/old-build-output.md).
- Open when deleting the build output that was listed: what the screen shows, stopping and going on, messages, exit status, or how it differs from `cargo clean`. [Delete build output with `clean_builds.py delete` and stop it with any key](references/project-scripts/build-output-deletion.md).
- Open when checking what makes a folder a build folder, what each part of it is and costs to build again, or why a file stayed. [What `clean_builds.py` takes for build output, and what it leaves alone](references/project-scripts/build-output-parts.md).
- Open when a `target` folder grows too fast, or before several checkouts share one `CARGO_TARGET_DIR`. [Keep Rust build folders small](references/project-scripts/small-build-folders.md).
- Open when judging a script before running it: its requirements, the programs it starts, the files it writes, its network use and its tests. [What the project scripts need, start and write](references/project-scripts/what-the-scripts-need-and-touch.md).

**Learn and write Rust**

- Open when learning a Rust concept from its explanation: ownership, traits, lifetimes, closures, async, modules, testing or the book's projects. [The Rust Programming Language](references/book/INDEX.md).
- Open when a short runnable program shows the answer faster than prose: formatting, matching, conversions, error handling or macros. [Rust by Example](references/by-example/INDEX.md).
- Open when exact language rules decide the question: syntax, grammar, type layout, temporaries and drop order, name resolution, attributes or const evaluation. [The Rust Reference](references/language/INDEX.md).
- Open when writing or reviewing `unsafe` code: aliasing, variance, drop check, uninitialized memory, `Send` and `Sync`, FFI or a hand-written `Vec` and `Arc`. [The Rustonomicon](references/unsafe-rust/INDEX.md).
- Open when choosing an edition or migrating a crate to 2018, 2021 or 2024. [The Rust Edition Guide](references/editions/INDEX.md).
- Open when formatting Rust source or `Cargo.toml` by hand, or when checking what `rustfmt` produces and why. [The Rust Style Guide](references/style/INDEX.md).

**Call the library**

- Open when calling APIs that need an operating system: files, sockets, processes, threads, environment, time, `HashMap` or `Mutex`, or when looking up a keyword or attribute. [Standard library (`std`)](references/std/INDEX.md).
- Open when using primitives, slices, strings, `Option`, `Result`, iterators, formatting, pointers, atomics, SIMD or vendor intrinsics, with or without `std`. [Core library (`core`)](references/core/INDEX.md).
- Open when using `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque` or `format!`. [Allocation library (`alloc`)](references/alloc/INDEX.md).
- Open when a procedural macro handles `TokenStream`, `Span` or `Literal`, or when nightly benchmarks use `Bencher`. [`proc_macro` and `test` crates](references/compiler-crates/INDEX.md).

**Build, check and document**

- Open when a `Cargo.toml`, dependency, feature, workspace, profile, build script, registry or `cargo` subcommand is involved. [The Cargo Book](references/cargo/INDEX.md).
- Open when running or configuring Clippy, or when writing a Clippy lint. [Clippy documentation](references/clippy/INDEX.md).
- Open when writing doc comments, doctests or intra-doc links, or when running `rustdoc`. [The rustdoc Book](references/rustdoc/INDEX.md).
- Open when a `rustc` option, warning, lint name, target triple, platform requirement, PGO, LTO or coverage setup is in question. [The rustc Book](references/compiler/INDEX.md).
- Open when a diagnostic carries a code such as E0382 or E0277 and needs its cause, example and fix. [Compiler error codes](references/error-codes/INDEX.md).

**Track versions and nightly**

- Open when nightly code names a `#![feature(...)]` gate or a `-Z` flag. [The Rust Unstable Book](references/unstable-features/INDEX.md).
- Open when finding the version that stabilized, changed or removed something, from 0.1 to 1.100.1. [Rust release notes](references/releases/INDEX.md).

**Work on specialized targets**

- Open when programming a microcontroller with `no_std`: peripherals, HALs, interrupts, static guarantees or C interoperability. [The Embedded Rust Book](references/embedded/INDEX.md).
- Open when building, testing, debugging or contributing to `rustc` itself: queries, HIR, MIR, the trait solver, borrow checker or bootstrap. [Rust Compiler Development Guide](references/compiler-development/INDEX.md).

**Look across areas**

- Open when a question spans several areas or fits none of them clearly. [Reference index](references/INDEX.md).
- Open when checking which upstream files, commits and licenses the pages come from. [Source provenance](references/source-provenance.md).

# Context For Open Source

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/) when dealing with defects or issues that may come up from interpreting this skill's references.
