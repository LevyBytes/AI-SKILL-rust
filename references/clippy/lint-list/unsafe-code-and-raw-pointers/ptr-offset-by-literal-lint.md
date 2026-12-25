# `clippy::ptr_offset_by_literal` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.94.0.

Message: unneeded pointer offset

## What it does

Checks for usage of the `offset` pointer method with an integer
literal.

## Why is this bad?

The `add` and `sub` methods more accurately express the intent.

## Example

```rust,no_run
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();

unsafe {
    ptr.offset(-8);
}
```

Could be written:

```rust,no_run
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();

unsafe {
    ptr.sub(8);
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3151).
