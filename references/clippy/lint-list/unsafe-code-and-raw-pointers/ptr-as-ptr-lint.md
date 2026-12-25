# `clippy::ptr_as_ptr` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.51.0.

Message: casting using `as` between raw pointers that doesn't change their constness, where `pointer::cast` could take the place of `as`

## What it does

Checks for `as` casts between raw pointers that don't change their
constness, namely `*const T` to `*const U` and `*mut T` to `*mut U`.

## Why is this bad?

Though `as` casts between raw pointers are not terrible,
`pointer::cast` is safer because it cannot accidentally change the
pointer's mutability, nor cast the pointer to other types like `usize`.

## Example

```rust,no_run
let ptr: *const u32 = &42_u32;
let mut_ptr: *mut u32 = &mut 42_u32;
let _ = ptr as *const i32;
let _ = mut_ptr as *mut i32;
```

Use instead:

```rust,no_run
let ptr: *const u32 = &42_u32;
let mut_ptr: *mut u32 = &mut 42_u32;
let _ = ptr.cast::<i32>();
let _ = mut_ptr.cast::<i32>();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L699).
