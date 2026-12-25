# Rust 2018

- Open when asking which compiler release introduced this edition and the edition system. [Rust 2018: release version](rust-2018-release.md).
- Open when code from 2015 fails with unresolved imports and an overview of the new rules helps. [Path and module system changes: summary and motivation](path-and-module-system-changes.md).
- Open when removing `extern crate` or `#[macro_use]` lines, or when `alloc` or `test` still needs one. [No more `extern crate`, with an exception for sysroot crates, and importing macros with `use`](no-more-extern-crate.md).
- Open when replacing `extern crate name as other`. [Renaming crates](renaming-crates.md).
- Open when a path that began with `::` must start with `crate::` or with the name of a dependency. [The `crate` keyword refers to the current crate, and extern crate paths](crate-keyword-and-extern-crate-paths.md).
- Open when a module with submodules moves from `foo/mod.rs` to `foo.rs`. [No more `mod.rs`](no-more-mod-rs.md).
- Open when comparing how imports and other paths resolved before and after this edition in the top module. [Uniform use paths in the crate root: `use` paths](uniform-use-paths-in-the-crate-root.md).
- Open when an import inside a nested module should start from the current scope or from a dependency. [Uniform use paths in submodules](uniform-use-paths-in-submodules.md).
- Open when a trait method such as `fn foo(&self, u8);` is an error and needs parameter names. [Anonymous trait function parameters deprecated](anonymous-trait-function-parameters.md).
- Open when old code uses one of these words as a name, or writes a trait object without `dyn`. [New keywords: `dyn`, `async`, `await` and `try`](new-keywords.md).
- Open when the lint `tyvar_behind_raw_pointer` is an error on a method call. [Method dispatch for raw pointers to inference variables](raw-pointer-method-dispatch.md).
- Open when binaries or tests are found differently after an upgrade, or `cargo install` in a project fails. [Cargo changes: target discovery and `cargo install --path`](cargo-changes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
