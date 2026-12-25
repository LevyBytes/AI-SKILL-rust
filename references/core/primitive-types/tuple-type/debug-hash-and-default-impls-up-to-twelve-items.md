# `tuple`: `Debug`, `Hash`, `Default`, `ConstParamTy_` and `CloneFromCell`

## `Debug` for `(T,)`

```rust
impl<T: Debug> Debug for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0.

This trait is implemented for tuples up to twelve items long.

## `Hash` for `(T,)`

```rust
impl<T: Hash> Hash for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0.

This trait is implemented for tuples up to twelve items long.

## `ConstParamTy_` for `(T,)`

```rust
impl<T: ConstParamTy_> ConstParamTy_ for (T₁, T₂, …, Tₙ)
```

Nightly-only: `min_adt_const_params`.

This trait is implemented for tuples up to twelve items long.

## `Default` for `(T,)`

```rust
impl<T: Default> Default for (T₁, T₂, …, Tₙ)
```

Stable since 1.0.0; const is nightly-only: `const_default`.

This trait is implemented for tuples up to twelve items long.

## `CloneFromCell` for `(T,)`

```rust
impl<T: CloneFromCell> CloneFromCell for (T₁, T₂, …, Tₙ)
```

Nightly-only: `cell_get_cloned`.

This trait is implemented for tuples up to twelve items long.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L3123), [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs), [`tuple.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/tuple.rs).
