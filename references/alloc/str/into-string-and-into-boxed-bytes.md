# `str`: converting a `Box<str>` with `into_string` and `into_boxed_bytes`

## `into_boxed_bytes`

```rust
pub fn into_boxed_bytes(self: Box<str>) -> Box<[u8]>
```

`impl str`. Stable since 1.20.0.

Converts a `Box<str>` into a `Box<[u8]>` without copying or allocating.

### Examples

```rust
let s = "this is a string";
let boxed_str = s.to_owned().into_boxed_str();
let boxed_bytes = boxed_str.into_boxed_bytes();
assert_eq!(*boxed_bytes, *s.as_bytes());
```

## `into_string`

```rust
pub fn into_string(self: Box<str>) -> String
```

`impl str`. Stable since 1.4.0.

Converts a [`Box<str>`](../boxed/box-struct/box-struct.md) into a [`String`](../string/string-struct/string-struct.md) without copying or allocating.

### Examples

```rust
let string = String::from("birthday gift");
let boxed_str = string.clone().into_boxed_str();

assert_eq!(boxed_str.into_string(), string);
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L280).
