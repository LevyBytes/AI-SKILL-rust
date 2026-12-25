# Rust 1.19.0 (2017-07-20): Cargo and Misc

## Cargo

- [Build scripts can now add environment variables to the environment
  the crate is being compiled in.
  Example: `println!("cargo:rustc-env=FOO=bar");`](https://github.com/rust-lang/cargo/pull/3929)
- [Subcommands now replace the current process rather than spawning a new
  child process](https://github.com/rust-lang/cargo/pull/3970)
- [Workspace members can now accept glob file patterns](https://github.com/rust-lang/cargo/pull/3979)
- [Added `--all` flag to the `cargo bench` subcommand to run benchmarks of all
  the members in a given workspace.](https://github.com/rust-lang/cargo/pull/3988)
- [Updated `libssh2-sys` to 0.2.6](https://github.com/rust-lang/cargo/pull/4008)
- [Target directory path is now in the cargo metadata](https://github.com/rust-lang/cargo/pull/4022)
- [Cargo no longer checks out a local working directory for the
  crates.io index](https://github.com/rust-lang/cargo/pull/4026) This should provide smaller file size for the
  registry, and improve cloning times, especially on Windows machines.
- [Added an `--exclude` option for excluding certain packages when using the
  `--all` option](https://github.com/rust-lang/cargo/pull/4031)
- [Cargo will now automatically retry when receiving a 5xx error
  from crates.io](https://github.com/rust-lang/cargo/pull/4032)
- [The `--features` option now accepts multiple comma or space
  delimited values.](https://github.com/rust-lang/cargo/pull/4084)
- [Added support for custom target specific runners](https://github.com/rust-lang/cargo/pull/3954)

## Misc

- [Added `rust-windbg.cmd`](https://github.com/rust-lang/rust/pull/39983) for loading rust `.natvis` files in the
  Windows Debugger.
- [Rust will now release XZ compressed packages](https://github.com/rust-lang/rust-installer/pull/57)
- [rustup will now prefer to download rust packages with
  XZ compression](https://github.com/rust-lang-nursery/rustup.rs/pull/1100) over GZip packages.
- [Added the ability to escape `#` in rust documentation](https://github.com/rust-lang/rust/pull/41785) By adding
  additional `#`'s ie. `##` is now `#`

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
