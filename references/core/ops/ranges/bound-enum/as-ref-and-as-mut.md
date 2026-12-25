# `Bound`: `as_ref` and `as_mut`

## `as_ref`

```rust
pub fn as_ref(&self) -> Bound<&T>
```

`impl<T> Bound<T>`. Stable since 1.65.0; const is nightly-only: `const_range`.

Converts from `&Bound<T>` to `Bound<&T>`.

## `as_mut`

```rust
pub const fn as_mut(&mut self) -> Bound<&mut T>
```

`impl<T> Bound<T>`. Nightly-only: `bound_as_ref`.

Converts from `&mut Bound<T>` to `Bound<&mut T>`.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L727).
