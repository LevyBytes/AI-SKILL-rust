# `clippy::type_repetition_in_bounds` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.38.0.

Message: types are repeated unnecessarily in trait bounds, use `+` instead of using `T: _, T: _`

## What it does

This lint warns about unnecessary type repetitions in trait bounds

## Why is this bad?

Repeating the type for every bound makes the code
less readable than combining the bounds

## Example

```rust,no_run
pub fn foo<T>(t: T) where T: Copy, T: Clone {}
```

Use instead:

```rust,no_run
pub fn foo<T>(t: T) where T: Copy + Clone {}
```

## Configuration

- [`max-trait-bounds`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#max-trait-bounds): The maximum number of bounds a trait can have to be linted (default: `3`)
- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`trait_bounds.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/trait_bounds.rs#L66).
