# Rust 1.13.0 (2016-11-10): Cargo and Tooling

## Cargo

* This release includes security fixes to both curl and OpenSSL.
* [Fix transitive doctests when panic=abort](https://github.com/rust-lang/cargo/pull/3021)
* [Add --all-features flag to cargo](https://github.com/rust-lang/cargo/pull/3038)
* [Reject path-based dependencies in `cargo package`](https://github.com/rust-lang/cargo/pull/3060)
* [Don't parse the home directory more than once](https://github.com/rust-lang/cargo/pull/3078)
* [Don't try to generate Cargo.lock on empty workspaces](https://github.com/rust-lang/cargo/pull/3092)
* [Update OpenSSL to 1.0.2j](https://github.com/rust-lang/cargo/pull/3121)
* [Add license and license_file to cargo metadata output](https://github.com/rust-lang/cargo/pull/3110)
* [Make crates-io registry URL optional in config; ignore all changes to
  source.crates-io](https://github.com/rust-lang/cargo/pull/3089)
* [Don't download dependencies from other platforms](https://github.com/rust-lang/cargo/pull/3123)
* [Build transitive dev-dependencies when needed](https://github.com/rust-lang/cargo/pull/3125)
* [Add support for per-target rustflags in .cargo/config](https://github.com/rust-lang/cargo/pull/3157)
* [Avoid updating registry when adding existing deps](https://github.com/rust-lang/cargo/pull/3144)
* [Warn about path overrides that won't work](https://github.com/rust-lang/cargo/pull/3136)
* [Use workspaces during `cargo install`](https://github.com/rust-lang/cargo/pull/3146)
* [Leak mspdbsrv.exe processes on Windows](https://github.com/rust-lang/cargo/pull/3162)
* [Add --message-format flag](https://github.com/rust-lang/cargo/pull/3000)
* [Pass target environment for rustdoc](https://github.com/rust-lang/cargo/pull/3205)
* [Use `CommandExt::exec` for `cargo run` on Unix](https://github.com/rust-lang/cargo/pull/2818)
* [Update curl and curl-sys](https://github.com/rust-lang/cargo/pull/3241)
* [Call rustdoc test with the correct cfg flags of a package](https://github.com/rust-lang/cargo/pull/3242)

## Tooling

* [rustdoc: Add the `--sysroot` argument](https://github.com/rust-lang/rust/pull/36586)
* [rustdoc: Fix a couple of issues with the search results](https://github.com/rust-lang/rust/pull/35655)
* [rustdoc: remove the `!` from macro URLs and titles](https://github.com/rust-lang/rust/pull/35234)
* [gdb: Fix pretty-printing special-cased Rust types](https://github.com/rust-lang/rust/pull/35585)
* [rustdoc: Filter more incorrect methods inherited through Deref](https://github.com/rust-lang/rust/pull/36266)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
