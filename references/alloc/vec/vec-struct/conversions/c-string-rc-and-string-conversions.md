# `Vec`: `From` conversions with `CString`, `Rc<[T]>` and `String`

## `From<CString>` for `Vec<u8>`

```rust
impl From<CString> for Vec<u8> {
    fn from(s: CString) -> Vec<u8>;
}
```

Stable since 1.7.0.

Converts a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) into a [`Vec<u8>`](../vec-struct.md).

The conversion consumes the [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md), and removes the terminating NUL byte.

## `From<Vec<NonZero<u8>>>` for `CString`

```rust
impl From<Vec<NonZero<u8>>> for CString {
    fn from(v: Vec<NonZero<u8>>) -> CString;
}
```

Stable since 1.43.0.

Converts a [`Vec<NonZero<u8>>`](../vec-struct.md) into a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) without
copying nor checking for inner nul bytes.

## `From<Vec<T, A>>` for `Rc<[T], A>`

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Rc<[T], A> {
    fn from(v: Vec<T, A>) -> Rc<[T], A>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and moves `v`'s items into it.

### Example

```rust
# use std::rc::Rc;
let unique: Vec<i32> = vec![1, 2, 3];
let shared: Rc<[i32]> = Rc::from(unique);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<String>` for `Vec<u8>`

```rust
impl From<String> for Vec<u8> {
    fn from(string: String) -> Vec<u8>;
}
```

Stable since 1.14.0.

Converts the given [`String`](../../../string/string-struct/string-struct.md) to a vector [`Vec`](../vec-struct.md) that holds values of type [`u8`](../../../../core/primitive-types/integer-types/unsigned-types.md).

### Examples

```rust
let s1 = String::from("hello world");
let v1 = Vec::from(s1);

for b in v1 {
    println!("{b}");
}
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L741), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
