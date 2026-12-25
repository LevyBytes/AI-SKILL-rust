# Intrinsics about facts: `unreachable`, `assume` and `black_box`

## `unreachable`

```rust
pub const unsafe fn unreachable() -> !
```

`std::intrinsics::unreachable`, also `core::intrinsics::unreachable`. Nightly-only: `core_intrinsics`.

Informs the optimizer that this point in the code is not reachable,
enabling further optimizations.

N.B., this is very different from the `unreachable!()` macro: Unlike the
macro, which panics when it is executed, it is *undefined behavior* to
reach code marked with this function.

The stabilized version of this intrinsic is [`core::hint::unreachable_unchecked`](../../hint/unreachable-unchecked-function.md).

## `assume`

```rust
pub const unsafe fn assume(b: bool)
```

`std::intrinsics::assume`, also `core::intrinsics::assume`. Nightly-only: `core_intrinsics`.

Informs the optimizer that a condition is always true.
If the condition is false, the behavior is undefined.

No code is generated for this intrinsic, but the optimizer will try
to preserve it (and its condition) between passes, which may interfere
with optimization of surrounding code and reduce performance. It should
not be used if the invariant can be discovered by the optimizer on its
own, or if it does not enable any significant optimizations.

The stabilized version of this intrinsic is [`core::hint::assert_unchecked`](../../hint/assert-unchecked-function.md).

## `black_box`

```rust
pub const fn black_box<T>(dummy: T) -> T
```

`std::intrinsics::black_box`, also `core::intrinsics::black_box`. Nightly-only: `core_intrinsics`.

See documentation of [`std::hint::black_box`](../../hint/black-box-function.md) for details.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L460).
