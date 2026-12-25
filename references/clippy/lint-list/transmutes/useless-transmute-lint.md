# `clippy::useless_transmute` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: transmutes that have the same to and from types or could be a cast/coercion

## What it does

Checks for transmutes to the original type of the object
and transmutes that could be a cast.

## Why is this bad?

Readability. The code tricks people into thinking that
something complex is going on.

## Example

```rust,ignore
core::intrinsics::transmute(t); // where the result type is the same as `t`'s
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L429).
