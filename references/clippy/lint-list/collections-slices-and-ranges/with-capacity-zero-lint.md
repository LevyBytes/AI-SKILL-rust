# `clippy::with_capacity_zero` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.98.0.

Message: calling `with_capacity(0)` which is equivalent to `new()`

## What it does

Checks for calls to `with_capacity(0)` on standard library collections and types.

## Why is this bad?

Calling `with_capacity(0)` does not allocate any initial capacity and behaves identically
to `new()`. Using `new()` is more idiomatic, concise, and is a `const fn` for these types.

## Example

```rust
let v: Vec<i32> = Vec::with_capacity(0);
let s = String::with_capacity(0);
```

Use instead:

```rust
let v: Vec<i32> = Vec::new();
let s = String::new();
```

Source: [`with_capacity_zero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/with_capacity_zero.rs#L10).
