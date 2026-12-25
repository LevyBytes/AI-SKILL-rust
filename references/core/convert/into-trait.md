# `std::convert::Into` trait

```rust
pub trait Into<T>: Sized
```

`std::convert::Into`, also `core::convert::Into`. Stable since 1.0.0; const is nightly-only: `const_convert`.

A value-to-value conversion that consumes the input value. The
opposite of [`From`](from-trait/from-trait-and-method.md#from).

One should avoid implementing [`Into`](#into) and implement [`From`](from-trait/from-trait-and-method.md#from) instead.
Implementing [`From`](from-trait/from-trait-and-method.md#from) automatically provides one with an implementation of [`Into`](#into)
thanks to the blanket implementation in the standard library.

Prefer using [`Into`](#into) over [`From`](from-trait/from-trait-and-method.md#from) when specifying trait bounds on a generic function
to ensure that types that only implement [`Into`](#into) can be used as well.

**Note: This trait must not fail**. If the conversion can fail, use [`TryInto`](try-into-trait.md).

## Generic Implementations

- [`From`](from-trait/from-trait-and-method.md#from)`<T> for U` implies `Into<U> for T`
- [`Into`](#into) is reflexive, which means that `Into<T> for T` is implemented

## Implementing [`Into`](#into) for conversions to external types in old versions of Rust

Prior to Rust 1.41, if the destination type was not part of the current crate
then you couldn't implement [`From`](from-trait/from-trait-and-method.md#from) directly.
For example, take this code:

```rust
# #![allow(non_local_definitions)]
struct Wrapper<T>(Vec<T>);
impl<T> From<Wrapper<T>> for Vec<T> {
    fn from(w: Wrapper<T>) -> Vec<T> {
        w.0
    }
}
```

This will fail to compile in older versions of the language because Rust's orphaning rules
used to be a little bit more strict. To bypass this, you could implement [`Into`](#into) directly:

```rust
struct Wrapper<T>(Vec<T>);
impl<T> Into<Vec<T>> for Wrapper<T> {
    fn into(self) -> Vec<T> {
        self.0
    }
}
```

It is important to understand that [`Into`](#into) does not provide a [`From`](from-trait/from-trait-and-method.md#from) implementation
(as [`From`](from-trait/from-trait-and-method.md#from) does with [`Into`](#into)). Therefore, you should always try to implement [`From`](from-trait/from-trait-and-method.md#from)
and then fall back to [`Into`](#into) if [`From`](from-trait/from-trait-and-method.md#from) can't be implemented.

## Examples

[`String`](../../alloc/string/string-struct/string-struct.md) implements [`Into`](#into)`<`[`Vec`](../../alloc/vec/vec-struct/vec-struct.md)`<`[`u8`](../primitive-types/integer-types/unsigned-types.md)`>>`:

In order to express that we want a generic function to take all arguments that can be
converted to a specified type `T`, we can use a trait bound of [`Into`](#into)`<T>`.
For example: The function `is_hello` takes all arguments that can be converted into a
[`Vec`](../../alloc/vec/vec-struct/vec-struct.md)`<`[`u8`](../primitive-types/integer-types/unsigned-types.md)`>`.

```rust
fn is_hello<T: Into<Vec<u8>>>(s: T) {
   let bytes = b"hello".to_vec();
   assert_eq!(bytes, s.into());
}

let s = "hello".to_string();
is_hello(s);
```

## `into`

```rust
#[must_use]
fn into(self) -> T
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Converts this type into the (usually inferred) input type.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L451).
