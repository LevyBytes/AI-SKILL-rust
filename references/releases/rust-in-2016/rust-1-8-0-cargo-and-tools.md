# Rust 1.8.0 (2016-04-14): Misc and Cargo

## Misc

* [32-bit MSVC builds finally implement unwinding](https://github.com/rust-lang/rust/pull/30448).
  i686-pc-windows-msvc is now considered a tier-1 platform.
* [The `--print targets` flag prints a list of supported targets](https://github.com/rust-lang/rust/pull/31358).
* [The `--print cfg` flag prints the `cfg`s defined for the current
  target](https://github.com/rust-lang/rust/pull/31278).
* [`rustc` can be built with an new Cargo-based build system, written
  in Rust](https://github.com/rust-lang/rust/pull/31123).  It will eventually replace Rust's Makefile-based
  build system. To enable it configure with `configure --rustbuild`.
* [Errors for non-exhaustive `match` patterns now list up to 3 missing
  variants while also indicating the total number of missing variants
  if more than 3](https://github.com/rust-lang/rust/pull/31020).
* [Executable stacks are disabled on Linux and BSD](https://github.com/rust-lang/rust/pull/30859).
* The Rust Project now publishes binary releases of the standard
  library for a number of tier-2 targets:
  `armv7-unknown-linux-gnueabihf`, `powerpc-unknown-linux-gnu`,
  `powerpc64-unknown-linux-gnu`, `powerpc64le-unknown-linux-gnu`
  `x86_64-rumprun-netbsd`. These can be installed with
  tools such as [multirust](https://users.rust-lang.org/t/multirust-0-8-with-cross-std-installation/4901).

## Cargo

* [`cargo init` creates a new Cargo project in the current
  directory](https://github.com/rust-lang/cargo/pull/2081).  It is otherwise like `cargo new`.
* [Cargo has configuration keys for `-v` and
  `--color`](https://github.com/rust-lang/cargo/pull/2397). `verbose` and `color`, respectively, go in the
  `[term]` section of `.cargo/config`.
* [Configuration keys that evaluate to strings or integers can be set
  via environment variables](https://github.com/rust-lang/cargo/pull/2398). For example the `build.jobs` key
  can be set via `CARGO_BUILD_JOBS`. Environment variables take
  precedence over config files.
* [Target-specific dependencies support Rust `cfg` syntax for
  describing targets](https://github.com/rust-lang/cargo/pull/2328) so that dependencies for multiple
  targets can be specified together. [RFC 1361](https://github.com/rust-lang/rfcs/blob/master/text/1361-cargo-cfg-dependencies.md).
* [The environment variables `CARGO_TARGET_ROOT`, `RUSTC`, and
  `RUSTDOC` take precedence over the `build.target-dir`,
  `build.rustc`, and `build.rustdoc` configuration values](https://github.com/rust-lang/cargo/issues/2365).
* [The child process tree is killed on Windows when Cargo is
  killed](https://github.com/rust-lang/cargo/pull/2370).
* [The `build.target` configuration value sets the target platform,
  like `--target`](https://github.com/rust-lang/cargo/pull/2335).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
