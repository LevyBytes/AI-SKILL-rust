# The Rust Edition Guide

[Area overview](README.md).

- Open when asking what the guide to Rust editions covers. [Introduction to the Edition Guide](about-the-edition-guide.md).
- Open when choosing the `edition` of a package, or upgrading it with `cargo fix --edition`, also in workspaces, macros and builds without Cargo. [What are editions, and moving a project to a new one](what-are-editions/INDEX.md).
- Open when a crate has no `edition` key, or was written against the first stable language version. [Rust 2015: the default edition](rust-2015-default-edition.md).
- Open when moving code from 2015 to the 2018 edition, or when an old `extern crate`, `mod.rs`, `::` path, or a name such as `async` or `dyn` causes an error. [Rust 2018](rust-2018/INDEX.md).
- Open when moving code to the 2021 edition: `TryFrom` in the prelude, `resolver = "2"`, `array.into_iter()`, disjoint closure captures, `panic!` formats or reserved prefixes. [Rust 2021](rust-2021/INDEX.md).
- Open when moving code to the 2024 edition: `impl Trait` captures, temporaries in `if let`, `unsafe extern`, `static mut` references, the `gen` keyword, doctests or formatting. [Rust 2024](rust-2024/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
