# Rust 1.43.0 (2020-04-23): Cargo

- [You can now set config `[profile]`s in your `.cargo/config`, or through
  your environment.](https://github.com/rust-lang/cargo/pull/7823)
- [Cargo will now set `CARGO_BIN_EXE_<name>` pointing to a binary's
  executable path when running integration tests or benchmarks.](https://github.com/rust-lang/cargo/pull/7697)
  `<name>` is the name of your binary as-is e.g. If you wanted the executable
  path for a binary named `my-program`you would use `env!("CARGO_BIN_EXE_my-program")`.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
