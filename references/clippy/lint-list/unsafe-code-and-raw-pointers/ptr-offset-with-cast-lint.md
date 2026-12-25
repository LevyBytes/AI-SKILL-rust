# `clippy::ptr_offset_with_cast` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.30.0.

Message: unneeded pointer offset cast

## What it does

Checks for usage of the `offset` pointer method with a `usize` cast to an
`isize`.

## Why is this bad?

If we’re always increasing the pointer address, we can avoid the numeric
cast by using the `add` method instead.

## Example

```rust,no_run
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();
let offset = 1_usize;

unsafe {
    ptr.offset(offset as isize);
}
```

Could be written:

```rust,no_run
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();
let offset = 1_usize;

unsafe {
    ptr.add(offset);
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3185).
