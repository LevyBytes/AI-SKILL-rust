# `clippy::option_as_ref_deref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.42.0.

Message: using `as_ref().map(Deref::deref)`, which is more succinctly expressed as `as_deref()`

## What it does

Checks for usage of `_.as_ref().map(Deref::deref)` or its aliases (such as String::as_str).

## Why is this bad?

Readability, this can be written more concisely as
`_.as_deref()`.

## Example

```rust,no_run
# let opt = Some("".to_string());
opt.as_ref().map(String::as_str)
# ;
```

Can be written as

```rust,no_run
# let opt = Some("".to_string());
opt.as_deref()
# ;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2910).
