# Cargo 1.87 (2025-05-15): new features and changes

[ce948f46...rust-1.87.0](https://github.com/rust-lang/cargo/compare/ce948f46...rust-1.87.0)

## Added

- Add terminal integration via ANSI OSC 9;4 sequences via the
  `term.progress.term-integration` configuration field. This reports progress
  to the terminal emulator for display in places like the task bar.
  ([docs](../../cargo-reference/configuration/term.md#termprogressterm-integration))
  [#14615](https://github.com/rust-lang/cargo/pull/14615)
- Forward bash completions of third party subcommands
  [#15247](https://github.com/rust-lang/cargo/pull/15247)
- cargo-tree: Color the output.
  [#15242](https://github.com/rust-lang/cargo/pull/15242)
- cargo-package: add `--exclude-lockfile` flag, which will stop verifying the
  lock file if present.
  [#15234](https://github.com/rust-lang/cargo/pull/15234)

## Changed

- ❗️ Cargo now depends on OpenSSL v3. This implies that Cargo in the official
  Rust distribution will have a hard dependency on libatomic on 32-bit platforms.
  [#15232](https://github.com/rust-lang/cargo/pull/15232)
- Report `<target>.edition` deprecation to users.
  [#15321](https://github.com/rust-lang/cargo/pull/15321)
- Leverage clap for providing default values for `--vcs`, `--color`, and `--message-format` flags.
  [#15322](https://github.com/rust-lang/cargo/pull/15322)
- Mention "3" as a valid value for "resolver" field in error message
  [#15215](https://github.com/rust-lang/cargo/pull/15215)
- Uplift windows Cygwin DLL import libraries
  [#15193](https://github.com/rust-lang/cargo/pull/15193)
- Include the package name also in the target hint message.
  [#15199](https://github.com/rust-lang/cargo/pull/15199)
- cargo-add: collapse large feature lists
  [#15200](https://github.com/rust-lang/cargo/pull/15200)
- cargo-vendor: Add context which workspace failed to resolve
  [#15297](https://github.com/rust-lang/cargo/pull/15297)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-187-2025-05-15).
