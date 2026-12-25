# `Box`: `From<Cow<str>>` for `Box<dyn Error>`, and `Box<CStr>` from `&CStr`, `&mut CStr` and `Cow<CStr>`

## `From<Cow<'b, str>>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: Cow<'b, str>) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.22.0.

Converts a [`Cow`](../../../cow-enum/cow-enum.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md) + [`Send`](../../../../core/marker/send-trait.md) + [`Sync`](../../../../core/marker/sync-trait.md).

### Examples

```rust
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_cow_str_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

## `From<Cow<'b, str>>` for `Box<dyn Error + 'a>`

```rust
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + 'a> {
    fn from(err: Cow<'b, str>) -> Box<dyn Error + 'a>;
}
```

Stable since 1.22.0.

Converts a [`Cow`](../../../cow-enum/cow-enum.md) into a box of dyn [`Error`](../../../../core/error/error-trait/error-trait.md).

### Examples

```rust
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error>::from(a_cow_str_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

## `From<&CStr>` for `Box<CStr>`

```rust
impl From<&CStr> for Box<CStr> {
    fn from(s: &CStr) -> Box<CStr>;
}
```

Stable since 1.17.0.

Converts a `&CStr` into a `Box<CStr>`,
by copying the contents into a newly allocated [`Box`](../box-struct.md).

## `From<&mut CStr>` for `Box<CStr>`

```rust
impl From<&mut CStr> for Box<CStr> {
    fn from(s: &mut CStr) -> Box<CStr>;
}
```

Stable since 1.84.0.

Converts a `&mut CStr` into a `Box<CStr>`,
by copying the contents into a newly allocated [`Box`](../box-struct.md).

## `From<Cow<'_, CStr>>` for `Box<CStr>`

```rust
impl From<Cow<'_, CStr>> for Box<CStr> {
    fn from(cow: Cow<'_, CStr>) -> Box<CStr>;
}
```

Stable since 1.45.0.

Converts a `Cow<'a, CStr>` into a `Box<CStr>`,
by copying the contents if they are borrowed.

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L675), [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs).
