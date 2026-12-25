# `std::convert::AsRef` trait and its `as_ref` method

## `std::convert::AsRef` trait

```rust
pub trait AsRef<T: PointeeSized>: PointeeSized
```

`std::convert::AsRef`, also `core::convert::AsRef`.

Stable since 1.0.0; const is nightly-only: `const_convert`.

Used to do a cheap reference-to-reference conversion.

This trait is similar to [`AsMut`](../as-mut-trait.md) which is used for converting between mutable references.
If you need to do a costly conversion it is better to implement [`From`](../from-trait/from-trait-and-method.md#from) with type
`&T` or write a custom function.

## `as_ref`

```rust
fn as_ref(&self) -> &T
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Converts this type into a shared reference of the (usually inferred) input type.

## Examples

By using trait bounds we can accept arguments of different types as long as they can be
converted to the specified type `T`.

For example: By creating a generic function that takes an `AsRef<str>` we express that we
want to accept all references that can be converted to [`&str`](../../primitive-types/str-type/str-type.md) as an argument.
Since both [`String`](../../../alloc/string/string-struct/string-struct.md) and [`&str`](../../primitive-types/str-type/str-type.md) implement `AsRef<str>` we can accept both as input argument.

```rust
fn is_hello<T: AsRef<str>>(s: T) {
   assert_eq!("hello", s.as_ref());
}

let s = "hello";
is_hello(s);

let s = "hello".to_string();
is_hello(s);
```

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L220).
