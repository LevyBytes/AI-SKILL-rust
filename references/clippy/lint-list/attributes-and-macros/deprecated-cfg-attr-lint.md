# `clippy::deprecated_cfg_attr` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.32.0.

Message: usage of `cfg_attr(rustfmt)` instead of tool attributes

## What it does

Checks for `#[cfg_attr(rustfmt, rustfmt_skip)]` and suggests to replace it
with `#[rustfmt::skip]`.

## Why is this bad?

Since tool_attributes ([rust-lang/rust#44690](https://github.com/rust-lang/rust/issues/44690))
are stable now, they should be used instead of the old `cfg_attr(rustfmt)` attributes.

## Known problems

This lint doesn't detect crate level inner attributes, because they get
processed before the PreExpansionPass lints get executed. See
[#3123](https://github.com/rust-lang/rust-clippy/pull/3123#issuecomment-422321765)

## Example

```rust,no_run
#[cfg_attr(rustfmt, rustfmt_skip)]
fn main() { }
```

Use instead:

```rust,no_run
#[rustfmt::skip]
fn main() { }
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L107).
