# Cargo 1.94 (2026-03-05): docs and internal changes

## Documentation

- Clarify that `OUT_DIR` is not cleaned between builds.
  [#16437](https://github.com/rust-lang/cargo/pull/16437)
- Document the only possible values for `DEBUG` in build scripts.
  [#16413](https://github.com/rust-lang/cargo/pull/16413)
- Add best practice for how to check in generated files.
  [#16405](https://github.com/rust-lang/cargo/pull/16405)
- Document more services and permissions of the Cargo team.
  [#16402](https://github.com/rust-lang/cargo/pull/16402)
- FAQ: Include an entry on disk space.
  [#16349](https://github.com/rust-lang/cargo/pull/16349)

## Internal

- Cache Git submodules into the Git database for faster subsequent fetches.
  [#16246](https://github.com/rust-lang/cargo/pull/16246)
- Fixed Git partial OIDs being incorrectly zero-padded.
  [#16511](https://github.com/rust-lang/cargo/pull/16511)
- Migrate some cases to expect/reason.
  [#16461](https://github.com/rust-lang/cargo/pull/16461)
- Support in-memory only `Manifest` for libcargo
  [#16409](https://github.com/rust-lang/cargo/pull/16409)
- cargo-test-support: Use test name for dir when running tests.
  [#16121](https://github.com/rust-lang/cargo/pull/16121)
- test: Use a larger default term width.
  [#16403](https://github.com/rust-lang/cargo/pull/16403)
  [#16391](https://github.com/rust-lang/cargo/pull/16391)
- test: Adjust output for out-of-tree build-dir.
  [#16343](https://github.com/rust-lang/cargo/pull/16343)
- test: update to `proc_macro::tracked::path`.
  [#16380](https://github.com/rust-lang/cargo/pull/16380)
- test: Remove unused build script.
  [#16344](https://github.com/rust-lang/cargo/pull/16344)
- Update dependencies.
  [#16379](https://github.com/rust-lang/cargo/pull/16379)
  [#16381](https://github.com/rust-lang/cargo/pull/16381)
  [#16460](https://github.com/rust-lang/cargo/pull/16460)
  [#16457](https://github.com/rust-lang/cargo/pull/16457)
  [#16454](https://github.com/rust-lang/cargo/pull/16454)
  [#16507](https://github.com/rust-lang/cargo/pull/16507)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
