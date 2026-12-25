# `tuple`: `PartialEq`, `Eq`, `StructuralPartialEq`, `PartialOrd` and `Ord`

## `PartialEq` for `(T,)`

```rust
impl<T: PartialEq> PartialEq for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

This trait is implemented for tuples up to twelve items long.

## `Eq` for `(T,)`

```rust
impl<T: Eq> Eq for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

This trait is implemented for tuples up to twelve items long.

## `StructuralPartialEq` for `(T,)`

```rust
impl<T> StructuralPartialEq for (T₁, T₂, …, Tₙ)
```

Nightly-only: `structural_match`.

This trait is implemented for tuples up to twelve items long.

## `PartialOrd` for `(T,)`

```rust
impl<T: PartialOrd> PartialOrd for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

This trait is implemented for tuples up to twelve items long.

## `Ord` for `(T,)`

```rust
impl<T: Ord> Ord for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

This trait is implemented for tuples up to twelve items long.

Source: [`tuple.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/tuple.rs#L238).
