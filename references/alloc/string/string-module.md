# `std::string` module and ways to create a `String`

Module `std::string`, also `alloc::string`. Stable since 1.0.0.

A UTF-8–encoded, growable string.

This module contains the [`String`](string-struct/string-struct.md) type, the [`ToString`](to-string-trait.md) trait for
converting to strings, and several error types that may result from
working with [`String`](string-struct/string-struct.md)s.

## Examples

There are multiple ways to create a new [`String`](string-struct/string-struct.md) from a string literal:

```rust
let s = "Hello".to_string();

let s = String::from("world");
let s: String = "also this".into();
```

You can create a new [`String`](string-struct/string-struct.md) from an existing one by concatenating with
`+`:

```rust
let s = "Hello".to_string();

let message = s + " world!";
```

If you have a vector of valid UTF-8 bytes, you can make a [`String`](string-struct/string-struct.md) out of
it. You can do the reverse too.

```rust
let sparkle_heart = vec![240, 159, 146, 150];

// We know these bytes are valid, so we'll use `unwrap()`.
let sparkle_heart = String::from_utf8(sparkle_heart).unwrap();

assert_eq!("💖", sparkle_heart);

let bytes = sparkle_heart.into_bytes();

assert_eq!(bytes, [240, 159, 146, 150]);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
