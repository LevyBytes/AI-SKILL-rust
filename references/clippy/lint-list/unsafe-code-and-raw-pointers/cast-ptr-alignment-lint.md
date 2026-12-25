# `clippy::cast_ptr_alignment` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: cast from a pointer to a more strictly aligned pointer

## What it does

Checks for casts, using `as` or `pointer::cast`, from a
less strictly aligned pointer to a more strictly aligned pointer.

## Why is this bad?

Dereferencing the resulting pointer may be undefined behavior.

## Known problems

Using [`std::ptr::read_unaligned`](../../../core/ptr/read-unaligned-function.md) and [`std::ptr::write_unaligned`](../../../core/ptr/write-unaligned-function.md) or
similar on the resulting pointer is fine. Is over-zealous: casts with
manual alignment checks or casts like `u64` -> `u8` -> `u16` can be
fine. Miri is able to do a more in-depth analysis.

## Example

```rust,no_run
let _ = (&1u8 as *const u8) as *const u16;
let _ = (&mut 1u8 as *mut u8) as *mut u16;

(&1u8 as *const u8).cast::<u16>();
(&mut 1u8 as *mut u8).cast::<u16>();
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L366).
