# Migrating non-Cargo projects

If your project is not using Cargo as a build system, it may still be possible to make use of the automated lints to assist migrating to the next edition.
You can enable the migration lints as described above by enabling the appropriate [lint group](../../compiler/lints/lint-groups-and-listing.md).
For example, you can use the `#![warn(rust_2021_compatibility)]` attribute or the `-Wrust-2021-compatibility` or `--force-warns=rust-2021-compatibility` [CLI flag](../../compiler/lints/via-compiler-flag.md).

The next step is to apply those lints to your code.
There are several options here:

* Manually read the warnings and apply the suggestions recommended by the compiler.
* Use an editor or IDE that supports automatically applying suggestions.
  For example, [Visual Studio Code](https://code.visualstudio.com/) with the [Rust Analyzer extension](https://marketplace.visualstudio.com/items?itemName=matklad.rust-analyzer) has the ability to use the "Quick Fix" links to automatically apply suggestions.
  Many other editors and IDEs have similar functionality.
* Write a migration tool using the [`rustfix`](https://crates.io/crates/rustfix) library.
  This is the library that Cargo uses internally to take the [JSON messages](../../compiler/json-output/message-kinds-and-diagnostics.md) from the compiler and modify the source code.
  Check the [`examples` directory](https://github.com/rust-lang/cargo/tree/master/crates/rustfix/examples) for examples of how to use the library.

Source: [`advanced-migrations`](https://doc.rust-lang.org/1.100.1/edition-guide/editions/advanced-migrations.html#migrating-non-cargo-projects).
