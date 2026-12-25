# Rust 1.16.0 (2017-03-16): Cargo

* [The `cargo check` command does a type check of a project without
  building it](https://github.com/rust-lang/cargo/pull/3296)
* [crates.io will display CI badges from Travis and AppVeyor, if
  specified in Cargo.toml](https://github.com/rust-lang/cargo/pull/3546)
* [crates.io will display categories listed in Cargo.toml](https://github.com/rust-lang/cargo/pull/3301)
* [Compilation profiles accept integer values for `debug`, in addition
  to `true` and `false`. These are passed to `rustc` as the value to
  `-C debuginfo`](https://github.com/rust-lang/cargo/pull/3534)
* [Implement `cargo --version --verbose`](https://github.com/rust-lang/cargo/pull/3604)
* [All builds now output 'dep-info' build dependencies compatible with
  make and ninja](https://github.com/rust-lang/cargo/pull/3557)
* [Build all workspace members with `build --all`](https://github.com/rust-lang/cargo/pull/3511)
* [Document all workspace members with `doc --all`](https://github.com/rust-lang/cargo/pull/3515)
* [Path deps outside workspace are not members](https://github.com/rust-lang/cargo/pull/3443)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
