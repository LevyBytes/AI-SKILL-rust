# Cargo 1.100 (2026-11-12)

[eb98b54b...HEAD](https://github.com/rust-lang/cargo/compare/eb98b54b...HEAD)

## Changed

- ❗️ Cargo now uses a new directory layout for intermediate build artifacts.
  This unblocks feature development such as artifact garbage collection and cross-workspace caching.
  Tools that inspect the build directory may need to use
  [Cargo's JSON messages](../../cargo-reference/external-tools/json-messages-from-a-build.md#json-messages)
  to locate build artifacts instead of relying on the build directory layout.
  The layout is not a stable interface and is subject to change.
  ([build cache doc](../../cargo-reference/build-cache.md))
  [#17354](https://github.com/rust-lang/cargo/pull/17354)

## Fixed

- The automatic `git gc` run no longer fails
  when Git is configured with `safe.bareRepository=explicit`.
  [#17370](https://github.com/rust-lang/cargo/pull/17370)

## Nightly only

- `update-breaking`: Remove unstable `--breaking` option entirely.
  The experiment uncovered challenges with the current model of `cargo update`.
  We want to step back and rethink the user experience of upgrading dependencies.
  [#17333](https://github.com/rust-lang/cargo/pull/17333)
- `-Zembed-metadata`: Enable `-Zembed-metadata=no` by default on nightly Cargo
  [#17267](https://github.com/rust-lang/cargo/pull/17267)
  [#17374](https://github.com/rust-lang/cargo/pull/17374)
- `-Zmin-publish-age`: remove `registry.min-publish-age` support
  [#17353](https://github.com/rust-lang/cargo/pull/17353)
- `-Zscript`: Don't panic on a short closing fence before a non-ASCII char
  [#17274](https://github.com/rust-lang/cargo/pull/17274)
- `-Ztrim-paths`: Remove unremap file when running `cargo clean -p` in new build-dir layout
  [#17356](https://github.com/rust-lang/cargo/pull/17356)

## Documentation

- Adopt rust-lang/rust's LLM usage policy
  [#17330](https://github.com/rust-lang/cargo/pull/17330)
- cargo-clean: Improve descriptions for clean options
  [#17365](https://github.com/rust-lang/cargo/pull/17365)

## Internal

- Update dependencies.
  [#17364](https://github.com/rust-lang/cargo/pull/17364)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html).
