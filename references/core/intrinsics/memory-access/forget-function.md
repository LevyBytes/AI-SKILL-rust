# `std::intrinsics::forget`: skipping a destructor

```rust
pub const fn forget<T: ?Sized>(_: T)
```

`std::intrinsics::forget`, also `core::intrinsics::forget`. Nightly-only: `core_intrinsics`.

Moves a value out of scope without running drop glue.

This exists solely for [`crate::mem::forget_unsized`](../../mem/forget-and-forget-unsized.md#forget_unsized); normal `forget` uses
`ManuallyDrop` instead.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L629).
