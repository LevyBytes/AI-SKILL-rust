# Rust 1.17.0 (2017-04-27): Cargo and Misc

## Cargo

* [Add `cargo check --all`](https://github.com/rust-lang/cargo/pull/3731)
* [Add an option to ignore SSL revocation checking](https://github.com/rust-lang/cargo/pull/3699)
* [Add `cargo run --package`](https://github.com/rust-lang/cargo/pull/3691)
* [Add `required_features`](https://github.com/rust-lang/cargo/pull/3667)
* [Assume `build.rs` is a build script](https://github.com/rust-lang/cargo/pull/3664)
* [Find workspace via `workspace_root` link in containing member](https://github.com/rust-lang/cargo/pull/3562)

## Misc

* [Documentation is rendered with mdbook instead of the obsolete, in-tree
  `rustbook`](https://github.com/rust-lang/rust/pull/39633)
* [The "Unstable Book" documents nightly-only features](../../unstable-features/the-unstable-book.md)
* [Improve the style of the sidebar in rustdoc output](https://github.com/rust-lang/rust/pull/40265)
* [Configure build correctly on 64-bit CPU's with the armhf ABI](https://github.com/rust-lang/rust/pull/40261)
* [Fix MSP430 breakage due to `i128`](https://github.com/rust-lang/rust/pull/40257)
* [Preliminary Solaris/SPARCv9 support](https://github.com/rust-lang/rust/pull/39903)
* [`rustc` is linked statically on Windows MSVC targets](https://github.com/rust-lang/rust/pull/39837), allowing it to
  run without installing the MSVC runtime.
* [`rustdoc --test` includes file names in test names](https://github.com/rust-lang/rust/pull/39788)
* This release includes builds of `std` for `sparc64-unknown-linux-gnu`,
  `aarch64-unknown-linux-fuchsia`, and `x86_64-unknown-linux-fuchsia`.
* [Initial support for `aarch64-unknown-freebsd`](https://github.com/rust-lang/rust/pull/39491)
* [Initial support for `i686-unknown-netbsd`](https://github.com/rust-lang/rust/pull/39426)
* [This release no longer includes the old makefile build system](https://github.com/rust-lang/rust/pull/39431). Rust
  is built with a custom build system, written in Rust, and with Cargo.
* [Add Debug implementations for libcollection structs](https://github.com/rust-lang/rust/pull/39002)
* [`TypeId` implements `PartialOrd` and `Ord`](https://github.com/rust-lang/rust/pull/38981)
* [`--test-threads=0` produces an error](https://github.com/rust-lang/rust/pull/38945)
* [`rustup` installs documentation by default](https://github.com/rust-lang/rust/pull/40526)
* [The Rust source includes NatVis visualizations](https://github.com/rust-lang/rust/pull/39843). These can be used by
  WinDbg and Visual Studio to improve the debugging experience.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
