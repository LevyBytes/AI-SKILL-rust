# `Into` for every type that has `From`

## `Into` for `T`

```rust
impl<T, U> Into<U> for T where U: From<T> {
    fn into(self) -> U;
}
```

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
[`From<T> for U`](from-trait/from-trait-and-method.md#from) chooses to do.

## `Into` for `T`

```rust
impl<T, U> Into<U> for T where U: From<T> {
    fn into(self) -> U;
}
```

Stable since 1.0.0; const is nightly-only: `const_convert`.

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
[`From<T> for U`](from-trait/from-trait-and-method.md#from) chooses to do.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L769).
