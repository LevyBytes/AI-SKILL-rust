# Rust 1.53.0 (2021-06-17): Cargo and Rustdoc

## Cargo

- [Cargo now supports git repositories where the default `HEAD` branch is not
  "master".](https://github.com/rust-lang/cargo/pull/9392) This also includes a switch to the version 3 `Cargo.lock` format
  which can handle default branches correctly.
- [macOS targets now default to `unpacked` split-debuginfo.](https://github.com/rust-lang/cargo/pull/9298)
- [The `authors` field is no longer included in `Cargo.toml` for new
  projects.](https://github.com/rust-lang/cargo/pull/9282)

## Rustdoc

- [Added the `rustdoc::bare_urls` lint that warns when you have URLs
  without hyperlinks.](https://github.com/rust-lang/rust/pull/81764)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
