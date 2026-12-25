# `unexpected_cfgs` lint (warn by default)

The `unexpected_cfgs` lint detects unexpected conditional compilation conditions.

## Example

```text
rustc --check-cfg 'cfg()'
```

```rust,ignore (needs command line option)
#[cfg(widnows)]
fn foo() {}
```

This will produce:

```text
warning: unexpected `cfg` condition name: `widnows`
 --> lint_example.rs:1:7
  |
1 | #[cfg(widnows)]
  |       ^^^^^^^
  |
  = note: `#[warn(unexpected_cfgs)]` on by default
```

## Explanation

This lint is only active when [`--check-cfg`](../../checking-conditional-configurations/specifying-expected-names-and-values.md) arguments are being
passed to the compiler and triggers whenever an unexpected condition name or value is
used.

See the [Checking Conditional Configurations](../../checking-conditional-configurations/specifying-expected-names-and-values.md) section for more
details.

See the [Cargo Specifics](../../checking-conditional-configurations/cargo-specifics.md#check-cfg-in-lintsrust-table) section for configuring this lint in
`Cargo.toml`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unexpected-cfgs).
