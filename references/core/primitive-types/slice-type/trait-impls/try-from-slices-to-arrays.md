# `slice`: `TryFrom` slices for arrays and array references

## `TryFrom<&[T]>` for `[T; N]`

```rust
impl<T, const N: usize> TryFrom<&[T]> for [T; N] where T: Copy
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create an array `[T; N]` by copying from a slice `&[T]`.
Succeeds if `slice.len() == N`.

```rust
let bytes: [u8; 3] = [1, 0, 2];

let bytes_head: [u8; 2] = <[u8; 2]>::try_from(&bytes[0..2]).unwrap();
assert_eq!(1, u16::from_le_bytes(bytes_head));

let bytes_tail: [u8; 2] = bytes[1..3].try_into().unwrap();
assert_eq!(512, u16::from_le_bytes(bytes_tail));
```

## `TryFrom<&mut [T]>` for `[T; N]`

```rust
impl<T, const N: usize> TryFrom<&mut [T]> for [T; N] where T: Copy
```

Stable since 1.59.0; const is nightly-only: `const_convert`.

Tries to create an array `[T; N]` by copying from a mutable slice `&mut [T]`.
Succeeds if `slice.len() == N`.

```rust
let mut bytes: [u8; 3] = [1, 0, 2];

let bytes_head: [u8; 2] = <[u8; 2]>::try_from(&mut bytes[0..2]).unwrap();
assert_eq!(1, u16::from_le_bytes(bytes_head));

let bytes_tail: [u8; 2] = (&mut bytes[1..3]).try_into().unwrap();
assert_eq!(512, u16::from_le_bytes(bytes_tail));
```

## `TryFrom<&'a [T]>` for `&'a [T; N]`

```rust
impl<'a, T, const N: usize> TryFrom<&'a [T]> for &'a [T; N]
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create an array ref `&[T; N]` from a slice ref `&[T]`. Succeeds if
`slice.len() == N`.

```rust
let bytes: [u8; 3] = [1, 0, 2];

let bytes_head: &[u8; 2] = <&[u8; 2]>::try_from(&bytes[0..2]).unwrap();
assert_eq!(1, u16::from_le_bytes(*bytes_head));

let bytes_tail: &[u8; 2] = bytes[1..3].try_into().unwrap();
assert_eq!(512, u16::from_le_bytes(*bytes_tail));
```

## `TryFrom<&'a mut [T]>` for `&'a mut [T; N]`

```rust
impl<'a, T, const N: usize> TryFrom<&'a mut [T]> for &'a mut [T; N]
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create a mutable array ref `&mut [T; N]` from a mutable slice ref
`&mut [T]`. Succeeds if `slice.len() == N`.

```rust
let mut bytes: [u8; 3] = [1, 0, 2];

let bytes_head: &mut [u8; 2] = <&mut [u8; 2]>::try_from(&mut bytes[0..2]).unwrap();
assert_eq!(1, u16::from_le_bytes(*bytes_head));

let bytes_tail: &mut [u8; 2] = (&mut bytes[1..3]).try_into().unwrap();
assert_eq!(512, u16::from_le_bytes(*bytes_tail));
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L251).
