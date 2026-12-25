# `String`: `From<&mut str>`, `From<&String>` and conversions with `Box<str>`

## `From<&mut str>` for `String`

```rust
impl From<&mut str> for String {
    fn from(s: &mut str) -> String;
}
```

Stable since 1.44.0.

Converts a `&mut str` into a [`String`](../string-struct.md).

The result is allocated on the heap.

## `From<&String>` for `String`

```rust
impl From<&String> for String {
    fn from(s: &String) -> String;
}
```

Stable since 1.35.0.

Converts a `&String` into a [`String`](../string-struct.md).

This clones `s` and returns the clone.

## `From<Box<str>>` for `String`

```rust
impl From<Box<str>> for String {
    fn from(s: Box<str>) -> String;
}
```

Stable since 1.18.0.

Converts the given boxed `str` slice to a [`String`](../string-struct.md).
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

Converts the given [`String`](../string-struct.md) to a boxed `str` slice that is owned.

### Examples

```rust
let s1: String = String::from("hello world");
let s2: Box<str> = Box::from(s1);
let s3: String = String::from(s2);

assert_eq!("hello world", s3)
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3196).
