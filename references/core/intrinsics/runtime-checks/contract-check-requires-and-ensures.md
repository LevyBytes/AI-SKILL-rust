# Contract intrinsics: `contract_check_requires` and `contract_check_ensures`

## `contract_check_requires`

```rust
pub const fn contract_check_requires<C: Fn() -> bool + Copy>(cond: C)
```

`std::intrinsics::contract_check_requires`, also `core::intrinsics::contract_check_requires`. Nightly-only: `contracts_internals`; const is nightly-only: `contracts`.

Check if the pre-condition `cond` has been met.

By default, if `contract_checks` is enabled, this will panic with no unwind if the condition
returns false.

Note that this function is a no-op during constant evaluation.

## `contract_check_ensures`

```rust
pub const fn contract_check_ensures<C: Fn(&Ret) -> bool + Copy, Ret>(
    cond: Option<C>,
    ret: Ret,
) -> Ret
```

`std::intrinsics::contract_check_ensures`, also `core::intrinsics::contract_check_ensures`. Nightly-only: `contracts_internals`; const is nightly-only: `contracts`.

Check if the post-condition `cond` has been met.

By default, if `contract_checks` is enabled, this will panic with no unwind if the condition
returns false.

If `cond` is `None`, then no postcondition checking is performed.

Note that this function is a no-op during constant evaluation.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2801).
