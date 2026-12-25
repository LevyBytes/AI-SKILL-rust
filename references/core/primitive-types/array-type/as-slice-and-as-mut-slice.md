# `array`: `as_slice` and `as_mut_slice`

## `as_slice`

```rust
pub const fn as_slice(&self) -> &[T]
```

`impl<T, const N: usize> [T; N]`. Stable since 1.57.0; const since 1.57.0.

Returns a slice containing the entire array. Equivalent to `&s[..]`.

## `as_mut_slice`

```rust
pub const fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, const N: usize> [T; N]`. Stable since 1.57.0; const since 1.89.0.

Returns a mutable slice containing the entire array. Equivalent to
`&mut s[..]`.

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L667).
