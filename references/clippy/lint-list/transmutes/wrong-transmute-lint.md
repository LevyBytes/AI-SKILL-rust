# `clippy::wrong_transmute` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: transmutes that are confusing at best, undefined behavior at worst and always useless

## What it does

Checks for transmutes that can't ever be correct on any
architecture.

## Why is this bad?

It's basically guaranteed to be undefined behavior.

## Known problems

When accessing C, users might want to store pointer
sized objects in `extradata` arguments to save an allocation.

## Example

```rust,ignore
let ptr: *const T = core::intrinsics::transmute('x')
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L448).
