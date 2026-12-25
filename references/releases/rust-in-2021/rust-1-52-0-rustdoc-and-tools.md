# Rust 1.52.0 (2021-05-06): Rustdoc and Misc

## Rustdoc

- [Rustdoc lints are now treated as a tool lint, meaning that
  lints are now prefixed with `rustdoc::` (e.g. `#[warn(rustdoc::broken_intra_doc_links)]`).](https://github.com/rust-lang/rust/pull/80527)
  Using the old style is still allowed, and will become a warning in
  a future release.
- [Rustdoc now supports argument files.](https://github.com/rust-lang/rust/pull/82261)
- [Rustdoc now generates smart punctuation for documentation.](https://github.com/rust-lang/rust/pull/79423)
- [You can now use "task lists" in Rustdoc Markdown.](https://github.com/rust-lang/rust/pull/81766) E.g.
  ```markdown
  - [x] Complete
  - [ ] Todo
  ```

## Misc

- [You can now pass multiple filters to tests.](https://github.com/rust-lang/rust/pull/81356) E.g.
  `cargo test -- foo bar` will run all tests that match `foo` and `bar`.
- [Rustup now distributes PDB symbols for the `std` library on Windows,
  allowing you to see `std` symbols when debugging.](https://github.com/rust-lang/rust/pull/82218)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
