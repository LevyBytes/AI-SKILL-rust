# `clippy::transmute_ptr_to_ref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: transmutes from a pointer to a reference type

## What it does

Checks for transmutes from a pointer to a reference.

## Why is this bad?

This can always be rewritten with `&` and `*`.

## Known problems

- `mem::transmute` in statics and constants is stable from Rust 1.46.0,
while dereferencing raw pointer is not stable yet.
If you need to do this in those places,
you would have to use `transmute` instead.

## Example

```rust,ignore
unsafe {
    let _: &T = std::mem::transmute(p); // where p: *const T
}

// can be written:
let _: &T = &*p;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L293).
