# Cargo Specifics - Checking Conditional Configurations

This document is intended to summarize the principal ways Cargo interacts with
the `unexpected_cfgs` lint and `--check-cfg` flag.
For individual details, refer to the [`--check-cfg` documentation](specifying-expected-names-and-values.md) and
to the [Cargo book](../../cargo/the-cargo-book.md).

> The full list of well known cfgs (aka builtins) can be found under [Checking conditional configurations / Well known names and values](well-known-names-and-values.md).

## Cargo feature

*See the [`[features]` section in the Cargo book](../../cargo/cargo-reference/features/defining-features.md) for more details.*

With the `[features]` table, Cargo provides a mechanism to express conditional compilation and
optional dependencies. Cargo *automatically* declares corresponding cfgs for every feature as
expected.

`Cargo.toml`:

```toml
[features]
serde = ["dep:serde"]
my_feature = []
```

## `check-cfg` in `[lints.rust]` table

*See the [`[lints]` section in the Cargo book](../../cargo/cargo-reference/the-manifest-format/lints-section.md#the-lints-section) for more details.*

When using a statically known custom config (i.e., not dependent on a build-script), Cargo provides
the custom lint config `check-cfg` under `[lints.rust.unexpected_cfgs]`.

It can be used to set custom static [`--check-cfg`](specifying-expected-names-and-values.md) args, it is mainly useful when
the list of expected cfgs is known in advance.

`Cargo.toml`:

```toml
[lints.rust]
unexpected_cfgs = { level = "warn", check-cfg = ['cfg(has_foo)'] }
```

## `cargo::rustc-check-cfg` for `build.rs`/build-script

*See the [`cargo::rustc-check-cfg` section in the Cargo book](../../cargo/cargo-reference/build-scripts/output-instructions/rustc-cfg-and-rustc-check-cfg.md) for more details.*

When setting a custom config with [`cargo::rustc-cfg`](../../cargo/cargo-reference/build-scripts/output-instructions/rustc-cfg-and-rustc-check-cfg.md), Cargo provides the
corollary instruction: [`cargo::rustc-check-cfg`](../../cargo/cargo-reference/build-scripts/output-instructions/rustc-cfg-and-rustc-check-cfg.md) to expect custom configs.

`build.rs`:

```rust,ignore (cannot-test-this-because-has_foo-isnt-declared)
fn main() {
    println!("cargo::rustc-check-cfg=cfg(has_foo)");
    //        ^^^^^^^^^^^^^^^^^^^^^^ new with Cargo 1.80
    if has_foo() {
        println!("cargo::rustc-cfg=has_foo");
    }
}
```

Source: [`cargo-specifics`](https://doc.rust-lang.org/1.100.1/rustc/check-cfg/cargo-specifics.html).
