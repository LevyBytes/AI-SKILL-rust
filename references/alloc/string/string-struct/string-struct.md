# `std::string::String` struct

`std::string::String`, also `alloc::string::String`.

```rust
pub struct String { /* private fields */ }
```

Stable since 1.0.0.

A UTF-8–encoded, growable string.

`String` is the most common string type. It has ownership over the contents
of the string, stored in a heap-allocated buffer (see [Representation](representation-and-growth.md#representation)).
It is closely related to its borrowed counterpart, the primitive [`str`](../../../core/primitive-types/str-type/str-type.md).

## Examples

You can create a `String` from [a literal string](../../../core/primitive-types/str-type/str-type.md) with [`String::from`](../../../core/convert/from-trait/from-trait-and-method.md):

```rust
let hello = String::from("Hello, world!");
```

You can append a [`char`](../../../core/primitive-types/char-type/char-type.md) to a `String` with the [`push`](adding-text/push-and-push-str.md#push) method, and
append a [`&str`](../../../core/primitive-types/str-type/str-type.md) with the [`push_str`](adding-text/push-and-push-str.md#push_str) method:

```rust
let mut hello = String::from("Hello, ");

hello.push('w');
hello.push_str("orld!");
```

If you have a vector of UTF-8 bytes, you can create a `String` from it with
the [`from_utf8`](construction/from-utf8-and-from-utf8-unchecked.md#from_utf8) method:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

// We know these bytes are valid, so we'll use `unwrap()`.
let sparkle_heart = String::from_utf8(sparkle_heart).unwrap();

assert_eq!("💖", sparkle_heart);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L353).
