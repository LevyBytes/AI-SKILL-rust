# Does Cargo handle multi-platform packages or cross-compilation, and does it work on Windows?

Rust itself provides facilities for configuring sections of code based
on the platform. Cargo also supports [platform-specific
dependencies](../cargo-reference/specifying-dependencies/platform-specific-dependencies.md), and we plan to support more per-platform
configuration in `Cargo.toml` in the future.

In the longer-term, we’re looking at ways to conveniently cross-compile
packages using Cargo.

## Does Cargo work on Windows?

Yes!

All commits to Cargo are required to pass the local test suite on Windows.
If you encounter an issue while running on Windows, we consider it a bug, so [please file an
issue](https://github.com/rust-lang/cargo/issues).

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#does-cargo-handle-multi-platform-packages-or-cross-compilation).
