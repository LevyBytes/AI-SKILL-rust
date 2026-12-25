# `std::intrinsics::ub_checks`: whether undefined behavior is checked

```rust
pub const fn ub_checks() -> bool
```

`std::intrinsics::ub_checks`, also `core::intrinsics::ub_checks`, `core::ub_checks::check_library_ub`. Nightly-only: `core_intrinsics`.

Returns whether we should perform some UB-checking at runtime. This eventually evaluates to
`cfg!(ub_checks)`, but behaves different from `cfg!` when mixing crates built with different
flags: if the crate has UB checks enabled or carries the `#[rustc_preserve_ub_checks]`
attribute, evaluation is delayed until monomorphization (or until the call gets inlined into
a crate that does not delay evaluation further); otherwise it can happen any time.

The common case here is a user program built with ub_checks linked against the distributed
sysroot which is built without ub_checks but with `#[rustc_preserve_ub_checks]`.
For code that gets monomorphized in the user crate (i.e., generic functions and functions with
`#[inline]`), gating assertions on `ub_checks()` rather than `cfg!(ub_checks)` means that
assertions are enabled whenever the *user crate* has UB checks enabled. However, if the
user has UB checks disabled, the checks will still get optimized out. This intrinsic is
primarily used by [`crate::ub_checks::assert_unsafe_precondition`](../../ub-checks-module.md#assert_unsafe_precondition).

## Consteval

In consteval, this function currently returns `true`. This is because the value of the `ub_checks`
configuration can differ across crates, but we need this function to always return the same
value in consteval in order to avoid unsoundness.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2710).
