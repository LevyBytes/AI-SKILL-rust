# Branch intrinsics: `likely`, `unlikely`, `cold_path` and `select_unpredictable`

## `likely`

```rust
pub const fn likely(b: bool) -> bool
```

`std::intrinsics::likely`, also `core::intrinsics::likely`. Nightly-only: `core_intrinsics`.

Hints to the compiler that branch condition is likely to be true.
Returns the value passed to it.

Any use other than with `if` statements will probably not have an effect.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

This intrinsic does not have a stable counterpart.

## `unlikely`

```rust
pub const fn unlikely(b: bool) -> bool
```

`std::intrinsics::unlikely`, also `core::intrinsics::unlikely`. Nightly-only: `core_intrinsics`.

Hints to the compiler that branch condition is likely to be false.
Returns the value passed to it.

Any use other than with `if` statements will probably not have an effect.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

This intrinsic does not have a stable counterpart.

## `cold_path`

```rust
pub const fn cold_path()
```

`std::intrinsics::cold_path`, also `core::intrinsics::cold_path`. Nightly-only: `core_intrinsics`.

Hints to the compiler that current code path is cold.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`core::hint::cold_path`](../../hint/cold-path-function.md).

## `select_unpredictable`

```rust
pub const fn select_unpredictable<T>(b: bool, true_val: T, false_val: T) -> T
```

`std::intrinsics::select_unpredictable`, also `core::intrinsics::select_unpredictable`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_select_unpredictable`.

Returns either `true_val` or `false_val` depending on condition `b` with a
hint to the compiler that this condition is unlikely to be correctly
predicted by a CPU's branch predictor (e.g. a binary search).

This is otherwise functionally equivalent to `if b { true_val } else { false_val }`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The public form of this intrinsic is [`core::hint::select_unpredictable`](../../hint/select-unpredictable-function.md).
However unlike the public form, the intrinsic will not drop the value that
is not selected.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L511).
