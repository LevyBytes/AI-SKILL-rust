# `Rc`: `From` C strings, a plain value and an array

## `From<CString>` for `Rc<CStr>`

```rust
impl From<CString> for Rc<CStr> {
    fn from(s: CString) -> Rc<CStr>;
}
```

Stable since 1.24.0.

Converts a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) into an [`Rc<CStr>`](../rc-struct.md) by moving the [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md)
data into a new [`Rc`](../rc-struct.md) buffer.

## `From<&CStr>` for `Rc<CStr>`

```rust
impl From<&CStr> for Rc<CStr> {
    fn from(s: &CStr) -> Rc<CStr>;
}
```

Stable since 1.24.0.

Converts a `&CStr` into a `Rc<CStr>`,
by copying the contents into a newly allocated [`Rc`](../rc-struct.md).

## `From<&mut CStr>` for `Rc<CStr>`

```rust
impl From<&mut CStr> for Rc<CStr> {
    fn from(s: &mut CStr) -> Rc<CStr>;
}
```

Stable since 1.84.0.

Converts a `&mut CStr` into a `Rc<CStr>`,
by copying the contents into a newly allocated [`Rc`](../rc-struct.md).

## `From<T>` for `Rc<T>`

```rust
impl<T> From<T> for Rc<T> {
    fn from(t: T) -> Self;
}
```

Stable since 1.6.0.

Converts a generic type `T` into an `Rc<T>`

The conversion allocates on the heap and moves `t`
from the stack into it.

### Example

```rust
# use std::rc::Rc;
let x = 5;
let rc = Rc::new(5);

assert_eq!(Rc::from(x), rc);
```

## `From<[T; N]>` for `Rc<[T]>`

```rust
impl<T, const N: usize> From<[T; N]> for Rc<[T]> {
    fn from(v: [T; N]) -> Rc<[T]>;
}
```

Stable since 1.74.0.

Converts a [`[T; N]`](../../../../core/primitive-types/array-type/array-type.md) into an `Rc<[T]>`.

The conversion moves the array into a newly allocated `Rc`.

### Example

```rust
# use std::rc::Rc;
let original: [i32; 3] = [1, 2, 3];
let shared: Rc<[i32]> = Rc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L948), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs).
