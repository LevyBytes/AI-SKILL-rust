# `Box`: `From` conversions with `CString`, `Rc` and `String`

## `From<Box<CStr>>` for `CString`

```rust
impl From<Box<CStr>> for CString {
    fn from(s: Box<CStr>) -> CString;
}
```

Stable since 1.18.0.

Converts a [`Box<CStr>`](../box-struct.md) into a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) without copying or allocating.

## `From<CString>` for `Box<CStr>`

```rust
impl From<CString> for Box<CStr> {
    fn from(s: CString) -> Box<CStr>;
}
```

Stable since 1.20.0.

Converts a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) into a [`Box<CStr>`](../box-struct.md) without copying or allocating.

## `From<Box<T, A>>` for `Rc<T, A>`

```rust
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Rc<T, A> {
    fn from(v: Box<T, A>) -> Rc<T, A>;
}
```

Stable since 1.21.0.

Move a boxed object to a new, reference counted, allocation.

### Example

```rust
# use std::rc::Rc;
let original: Box<i32> = Box::new(1);
let shared: Rc<i32> = Rc::from(original);
assert_eq!(1, *shared);
```

## `From<Box<str>>` for `String`

```rust
impl From<Box<str>> for String {
    fn from(s: Box<str>) -> String;
}
```

Stable since 1.18.0.

Converts the given boxed `str` slice to a [`String`](../../../string/string-struct/string-struct.md).
It is notable that the `str` slice is owned.

### Examples

```rust
let s1: String = String::from("hello world");
let s2: Box<str> = s1.into_boxed_str();
let s3: String = String::from(s2);

assert_eq!("hello world", s3)
```

## `From<String>` for `Box<str>`

```rust
impl From<String> for Box<str> {
    fn from(s: String) -> Box<str>;
}
```

Stable since 1.20.0.

Converts the given [`String`](../../../string/string-struct/string-struct.md) to a boxed `str` slice that is owned.

### Examples

```rust
let s1: String = String::from("hello world");
let s2: Box<str> = Box::from(s1);
let s3: String = String::from(s2);

assert_eq!("hello world", s3)
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L810), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
