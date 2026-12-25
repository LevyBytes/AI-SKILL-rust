# `Cow`: `From<&CString>` and `From<&str>`, and into `Rc` and `String`

## `From<&'a CString>` for `Cow<'a, CStr>`

```rust
impl<'a> From<&'a CString> for Cow<'a, CStr> {
    fn from(s: &'a CString) -> Cow<'a, CStr>;
}
```

Stable since 1.28.0.

Converts a `&`[`CString`](../ffi-c-str/cstring-struct/cstring-struct.md) into a borrowed [`Cow`](cow-enum.md) without copying or allocating.

## `From<Cow<'a, B>>` for `Rc<B>`

```rust
impl<'a, B> From<Cow<'a, B>> for Rc<B> where B: ToOwned + ?Sized, Rc<B>: From<&'a B> + From<B::Owned> {
    fn from(cow: Cow<'a, B>) -> Rc<B>;
}
```

Stable since 1.45.0.

Creates a reference-counted pointer from a clone-on-write pointer by
copying its content.

### Example

```rust
# use std::rc::Rc;
# use std::borrow::Cow;
let cow: Cow<'_, str> = Cow::Borrowed("eggplant");
let shared: Rc<str> = Rc::from(cow);
assert_eq!("eggplant", &shared[..]);
```

## `From<Cow<'a, str>>` for `String`

```rust
impl<'a> From<Cow<'a, str>> for String {
    fn from(s: Cow<'a, str>) -> String;
}
```

Stable since 1.14.0.

Converts a clone-on-write string to an owned
instance of [`String`](../string/string-struct/string-struct.md).

This extracts the owned string,
clones the string if it is not already owned.

### Example

```rust
# use std::borrow::Cow;
// If the string is not owned...
let cow: Cow<'_, str> = Cow::Borrowed("eggplant");
// It will allocate on the heap and copy the string.
let owned: String = String::from(cow);
assert_eq!(&owned[..], "eggplant");
```

## `From<&'a str>` for `Cow<'a, str>`

```rust
impl<'a> From<&'a str> for Cow<'a, str> {
    fn from(s: &'a str) -> Cow<'a, str>;
}
```

Stable since 1.0.0.

Converts a string slice into a [`Borrowed`](cow-enum.md) variant.
No heap allocation is performed, and the string
is not copied.

### Example

```rust
# use std::borrow::Cow;
assert_eq!(Cow::from("eggplant"), Cow::Borrowed("eggplant"));
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L902), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
