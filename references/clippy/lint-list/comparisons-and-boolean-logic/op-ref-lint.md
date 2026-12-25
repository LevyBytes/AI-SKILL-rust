# `clippy::op_ref` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: taking a reference to satisfy the type constraints on `==`

## What it does

Checks for arguments to `==` which have their address
taken to satisfy a bound
and suggests to dereference the other argument instead

## Why is this bad?

It is more idiomatic to dereference the other argument.

## Example

```rust,ignore
&x == y
```

Use instead:

```rust,ignore
x == *y
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L884).
