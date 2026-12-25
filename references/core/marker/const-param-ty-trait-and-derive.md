# `ConstParamTy_` trait and the `ConstParamTy` derive macro

## `ConstParamTy_` trait

```rust
pub trait ConstParamTy_: StructuralPartialEq + Eq
```

`std::marker::ConstParamTy_`, also `core::marker::ConstParamTy_`. Nightly-only: `const_param_ty_trait`.

A marker for types which can be used as types of `const` generic parameters.

These types must have a proper equivalence relation (`Eq`) and it must be automatically
derived (`StructuralPartialEq`). There's a hard-coded check in the compiler ensuring
that all fields are also `ConstParamTy`, which implies that recursively, all fields
are `StructuralPartialEq`.

## `ConstParamTy` derive macro

```rust
#[derive(ConstParamTy)]
```

`core::marker::ConstParamTy`. Nightly-only: `min_adt_const_params`.

Derive macro generating an impl of the trait `ConstParamTy`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1104).
