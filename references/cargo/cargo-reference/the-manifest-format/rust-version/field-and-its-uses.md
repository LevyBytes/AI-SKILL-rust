# Rust version: the `rust-version` field and its uses

## The `rust-version` field

The `rust-version` field tells cargo what version of the
Rust toolchain you support for your package.
See the Rust version chapter for more detail.

## Rust Version

The `rust-version` field is an optional key that tells cargo what version of the
Rust toolchain you support for your package.

```toml
[package]
# ...
rust-version = "1.56"
```

The Rust version must be a bare version number with at least one component; it
cannot include semver operators or pre-release identifiers. Compiler pre-release
identifiers such as -nightly will be ignored while checking the Rust version.

> **MSRV:** Respected as of 1.56

## Uses

**Diagnostics:**

When your package is compiled on an unsupported toolchain, Cargo will report that as an error to the user. This makes the support expectations clear and avoids reporting a less direct diagnostic like invalid syntax or missing functionality
in the standard library. This affects all [Cargo targets](../cargo-targets/library-and-binaries.md) in the
package, including binaries, examples, test suites, benchmarks, etc.
A user can opt-in to an unsupported build of a package with the `--ignore-rust-version` flag.

**Development aid:**

`cargo add` will auto-select the dependency's version requirement to be the latest version compatible with your `rust-version`.
If that isn't the latest version, `cargo add` will inform users so they can make the choice on whether to keep it or update your `rust-version`.

The [resolver](../../specifying-dependencies/dependency-resolution/rust-version.md) may take Rust version into account when picking dependencies.

Other tools may also take advantage of it, like `cargo clippy`'s
[`incompatible_msrv` lint](../../../../clippy/lint-list/banned-and-newer-apis/incompatible-msrv-lint.md).

> [!NOTE]
> The `rust-version` may be ignored using the `--ignore-rust-version` option.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html), [`rust-version`](https://doc.rust-lang.org/1.100.1/cargo/reference/rust-version.html).
