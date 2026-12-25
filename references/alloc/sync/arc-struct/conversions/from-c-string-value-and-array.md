# `Arc`: `From` C strings, a plain value and an array

## `From<CString>` for `Arc<CStr>`

```rust
impl From<CString> for Arc<CStr> {
    fn from(s: CString) -> Arc<CStr>;
}
```

Stable since 1.24.0.

Converts a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) into an [`Arc<CStr>`](../arc-struct.md) by moving the [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md)
data into a new [`Arc`](../arc-struct.md) buffer.

## `From<&CStr>` for `Arc<CStr>`

```rust
impl From<&CStr> for Arc<CStr> {
    fn from(s: &CStr) -> Arc<CStr>;
}
```

Stable since 1.24.0.

Converts a `&CStr` into a `Arc<CStr>`,
by copying the contents into a newly allocated [`Arc`](../arc-struct.md).

## `From<&mut CStr>` for `Arc<CStr>`

```rust
impl From<&mut CStr> for Arc<CStr> {
    fn from(s: &mut CStr) -> Arc<CStr>;
}
```

Stable since 1.84.0.

Converts a `&mut CStr` into a `Arc<CStr>`,
by copying the contents into a newly allocated [`Arc`](../arc-struct.md).

## `From<T>` for `Arc<T>`

```rust
impl<T> From<T> for Arc<T> {
    fn from(t: T) -> Self;
}
```

Stable since 1.6.0.

Converts a `T` into an `Arc<T>`

The conversion moves the value into a
newly allocated `Arc`. It is equivalent to
calling `Arc::new(t)`.

### Example

```rust
# use std::sync::Arc;
let x = 5;
let arc = Arc::new(5);

assert_eq!(Arc::from(x), arc);
```

## `From<[T; N]>` for `Arc<[T]>`

```rust
impl<T, const N: usize> From<[T; N]> for Arc<[T]> {
    fn from(v: [T; N]) -> Arc<[T]>;
}
```

Stable since 1.74.0.

Converts a [`[T; N]`](../../../../core/primitive-types/array-type/array-type.md) into an `Arc<[T]>`.

The conversion moves the array into a newly allocated `Arc`.

### Example

```rust
# use std::sync::Arc;
let original: [i32; 3] = [1, 2, 3];
let shared: Arc<[i32]> = Arc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L912), [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs).
