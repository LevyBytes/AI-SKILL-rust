# Rust 1.20.0 (2017-08-31): Cargo

- [Cargo API token location moved from `~/.cargo/config` to
  `~/.cargo/credentials`.](https://github.com/rust-lang/cargo/pull/3978)
- [Cargo will now build `main.rs` binaries that are in sub-directories of
  `src/bin`.](https://github.com/rust-lang/cargo/pull/4214) ie. Having `src/bin/server/main.rs` and
  `src/bin/client/main.rs` generates `target/debug/server` and `target/debug/client`
- [You can now specify version of a binary when installed through
  `cargo install` using `--vers`.](https://github.com/rust-lang/cargo/pull/4229)
- [Added `--no-fail-fast` flag to cargo to run all benchmarks regardless of
  failure.](https://github.com/rust-lang/cargo/pull/4248)
- [Changed the convention around which file is the crate root.](https://github.com/rust-lang/cargo/pull/4259)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
