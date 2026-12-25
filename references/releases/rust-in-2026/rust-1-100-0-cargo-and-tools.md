# Rust 1.100.0 (2026-11-12): Cargo, Rustdoc and Other

## Cargo

- Introduced Cargo's own linting system: some Cargo warnings are now emitted as lints that users can control in the `[lints.cargo]` table. This includes a new built-in unused dependency check via the `cargo::unused_dependencies` lint. [docs](../../cargo/cargo-reference/lints/configuring-lints-and-groups.md) [#17298](https://github.com/rust-lang/cargo/pull/17298)
- Introduced minimum publish age configurations, also known as dependency cooldowns. When the relevant config is set, the resolver ignores versions published more recently than that, unless they are already in `Cargo.lock`. ([RFC 3923](https://rust-lang.github.io/rfcs/3923-cargo-min-publish-age.html)) [docs](../../cargo/cargo-reference/specifying-dependencies/dependency-resolution/publish-age-and-yanked-versions.md#publish-age) [#17335](https://github.com/rust-lang/cargo/pull/17335)
- cargo-install: now uses the existing lockfile in the `.crate` tarball by default. `--locked` in cargo install becomes a no-op. [#17388](https://github.com/rust-lang/cargo/pull/17388)
- Cargo now uses a new directory layout for intermediate build artifacts. Tools that inspect the build directory may need to use [Cargo’s JSON messages](../../cargo/cargo-reference/external-tools/json-messages-from-a-build.md#json-messages) to locate build artifacts instead of relying on the build directory layout. The layout is not a stable interface and is subject to change. ([build cache doc](../../cargo/cargo-reference/build-cache.md)) [#17354](https://github.com/rust-lang/cargo/pull/17354)

## Rustdoc

- [Add new `invalid_markdown_table` rustdoc lint](https://github.com/rust-lang/rust/pull/159583)

## Other

- [Test harness now allows passing `--test-threads` and `--color` multiple times, with later arguments overriding earlier ones](https://github.com/rust-lang/rust/pull/161312)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
