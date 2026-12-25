# `String`: `From` conversions with `Cow<str>`

## `From<Cow<'a, str>>` for `String`

```rust
impl<'a> From<Cow<'a, str>> for String {
    fn from(s: Cow<'a, str>) -> String;
}
```

Stable since 1.14.0.

Converts a clone-on-write string to an owned
instance of [`String`](../string-struct.md).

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

## `From<String>` for `Cow<'a, str>`

```rust
impl<'a> From<String> for Cow<'a, str> {
    fn from(s: String) -> Cow<'a, str>;
}
```

Stable since 1.0.0.

Converts a [`String`](../string-struct.md) into an [`Owned`](../../../cow-enum/cow-enum.md) variant.
No heap allocation is performed, and the string
is not copied.

### Example

```rust
# use std::borrow::Cow;
let s = "eggplant".to_string();
let s2 = "eggplant".to_string();
assert_eq!(Cow::from(s), Cow::<'static, str>::Owned(s2));
```

## `From<&'a String>` for `Cow<'a, str>`

```rust
impl<'a> From<&'a String> for Cow<'a, str> {
    fn from(s: &'a String) -> Cow<'a, str>;
}
```

Stable since 1.28.0.

Converts a [`String`](../string-struct.md) reference into a [`Borrowed`](../../../cow-enum/cow-enum.md) variant.
No heap allocation is performed, and the string
is not copied.

### Example

```rust
# use std::borrow::Cow;
let s = "eggplant".to_string();
assert_eq!(Cow::from(&s), Cow::Borrowed("eggplant"));
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3259).
