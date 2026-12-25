# `Vec`: `TryFrom` into `[T; N]`, `Box<[T; N]>` and `String`

## `TryFrom<Vec<T, A>>` for `Box<[T; N], A>`

```rust
impl<T, const N: usize, A: Allocator> TryFrom<Vec<T, A>> for Box<[T; N], A> {
    fn try_from(vec: Vec<T, A>) -> Result<Self, Self::Error>;
}
```

Stable since 1.66.0.

Attempts to convert a `Vec<T>` into a `Box<[T; N]>`.

Like [`Vec::into_boxed_slice`](into-boxed-slice-and-into-array.md#into_boxed_slice), this is in-place if `vec.capacity() == N`,
but will require a reallocation otherwise.

### Errors

Returns the original `Vec<T>` in the `Err` variant if
`boxed_slice.len()` does not equal `N`.

### Examples

This can be used with [`vec!`](../../../vec-macro.md) to create an array on the heap:

```rust
let state: Box<[f32; 100]> = vec![1.0; 100].try_into().unwrap();
assert_eq!(state.len(), 100);
```

## `TryFrom<Vec<u8>>` for `String`

```rust
impl TryFrom<Vec<u8>> for String {
    fn try_from(bytes: Vec<u8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.87.0.

Converts the given [`Vec<u8>`](../vec-struct.md) into a  [`String`](../../../string/string-struct/string-struct.md) if it contains valid UTF-8 data.

### Examples

```rust
let s1 = b"hello world".to_vec();
let v1 = String::try_from(s1).unwrap();
assert_eq!(v1, "hello world");

```

## `TryFrom<Vec<T, A>>` for `[T; N]`

```rust
impl<T, A: Allocator, const N: usize> TryFrom<Vec<T, A>> for [T; N] {
    fn try_from(vec: Vec<T, A>) -> Result<[T; N], Vec<T, A>>;
}
```

Stable since 1.48.0; const is nightly-only: `const_convert`.

Gets the entire contents of the `Vec<T>` as an array,
if its size exactly matches that of the requested array.

### Examples

```rust
assert_eq!(vec![1, 2, 3].try_into(), Ok([1, 2, 3]));
assert_eq!(<Vec<i32>>::new().try_into(), Ok([]));
```

If the length doesn't match, the input comes back in `Err`:

```rust
let r: Result<[i32; 4], _> = (0..10).collect::<Vec<_>>().try_into();
assert_eq!(r, Err(vec![0, 1, 2, 3, 4, 5, 6, 7, 8, 9]));
```

If you're fine with just getting a prefix of the `Vec<T>`,
you can call [`.truncate(N)`](../removing-elements/truncate.md) first.

```rust
let mut v = String::from("hello world").into_bytes();
v.sort();
v.truncate(2);
let [a, b]: [_; 2] = v.try_into().unwrap();
assert_eq!(a, b' ');
assert_eq!(b, b'd');
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L284), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs), [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
