# `Cow`: `From` conversions with `CString`, `&CStr` and `Box<CStr>`, and into `Box<dyn Error>`

## `From<Cow<'b, str>>` for `Box<dyn Error + 'a>`

```rust
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + 'a> {
    fn from(err: Cow<'b, str>) -> Box<dyn Error + 'a>;
}
```

Stable since 1.22.0.

Converts a [`Cow`](cow-enum.md) into a box of dyn [`Error`](../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error>::from(a_cow_str_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

## `From<Cow<'a, CStr>>` for `CString`

```rust
impl<'a> From<Cow<'a, CStr>> for CString {
    fn from(s: Cow<'a, CStr>) -> Self;
}
```

Stable since 1.28.0.

Converts a `Cow<'a, CStr>` into a `CString`, by copying the contents if they are
borrowed.

## `From<Cow<'_, CStr>>` for `Box<CStr>`

```rust
impl From<Cow<'_, CStr>> for Box<CStr> {
    fn from(cow: Cow<'_, CStr>) -> Box<CStr>;
}
```

Stable since 1.45.0.

Converts a `Cow<'a, CStr>` into a `Box<CStr>`,
by copying the contents if they are borrowed.

## `From<CString>` for `Cow<'a, CStr>`

```rust
impl<'a> From<CString> for Cow<'a, CStr> {
    fn from(s: CString) -> Cow<'a, CStr>;
}
```

Stable since 1.28.0.

Converts a [`CString`](../ffi-c-str/cstring-struct/cstring-struct.md) into an owned [`Cow`](cow-enum.md) without copying or allocating.

## `From<&'a CStr>` for `Cow<'a, CStr>`

```rust
impl<'a> From<&'a CStr> for Cow<'a, CStr> {
    fn from(s: &'a CStr) -> Cow<'a, CStr>;
}
```

Stable since 1.28.0.

Converts a [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md) into a borrowed [`Cow`](cow-enum.md) without copying or allocating.

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L696), [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs).
