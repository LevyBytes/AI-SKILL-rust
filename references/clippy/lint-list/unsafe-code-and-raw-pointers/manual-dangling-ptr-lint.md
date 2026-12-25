# `clippy::manual_dangling_ptr` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.88.0.

Message: casting small constant literals to pointers to create dangling pointers

## What it does

Checks for casts of small constant literals or `mem::align_of` results to raw pointers.

## Why is this bad?

This creates a dangling pointer and is better expressed as
{`std`, `core`}`::ptr::`{`dangling`, `dangling_mut`}.

## Example

```rust,no_run
let ptr = 4 as *const u32;
let aligned = std::mem::align_of::<u32>() as *const u32;
let mut_ptr: *mut i64 = 8 as *mut _;
```

Use instead:

```rust,no_run
let ptr = std::ptr::dangling::<u32>();
let aligned = std::ptr::dangling::<u32>();
let mut_ptr: *mut i64 = std::ptr::dangling_mut();
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L647).
