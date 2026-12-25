# `std::borrow::Borrow` trait and its `borrow` method

## `std::borrow::Borrow` trait

```rust
pub trait Borrow<Borrowed: ?Sized>
```

`std::borrow::Borrow`, also `core::borrow::Borrow`.

Stable since 1.0.0; const is nightly-only: `const_convert`.

A trait for borrowing data.

In Rust, it is common to provide different representations of a type for
different use cases. For instance, storage location and management for a
value can be specifically chosen as appropriate for a particular use via
pointer types such as [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) or [`Rc<T>`](../../alloc/rc/rc-struct/rc-struct.md). Beyond these generic
wrappers that can be used with any type, some types provide optional
facets providing potentially costly functionality. An example for such a
type is [`String`](../../alloc/string/string-struct/string-struct.md) which adds the ability to extend a string to the basic
[`str`](../primitive-types/str-type/str-type.md). This requires keeping additional information unnecessary for a
simple, immutable string.

These types provide access to the underlying data through references
to the type of that data. They are said to be ‘borrowed as’ that type.
For instance, a [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) can be borrowed as `T` while a [`String`](../../alloc/string/string-struct/string-struct.md)
can be borrowed as `str`.

Types express that they can be borrowed as some type `T` by implementing
`Borrow<T>`, providing a reference to a `T` in the trait’s
[`borrow`](#borrow) method. A type is free to borrow as several different types.
If it wishes to mutably borrow as the type, allowing the underlying data
to be modified, it can additionally implement [`BorrowMut<T>`](../borrow-module.md).

Further, when providing implementations for additional traits, it needs
to be considered whether they should behave identically to those of the
underlying type as a consequence of acting as a representation of that
underlying type. Generic code typically uses `Borrow<T>` when it relies
on the identical behavior of these additional trait implementations.
These traits will likely appear as additional trait bounds.

In particular `Eq`, `Ord` and `Hash` must be equivalent for
borrowed and owned values: `x.borrow() == y.borrow()` should give the
same result as `x == y`.

If generic code merely needs to work for all types that can
provide a reference to related type `T`, it is often better to use
[`AsRef<T>`](../convert/as-ref-trait/as-ref-trait-and-method.md) as more types can safely implement it.

## `borrow`

```rust
fn borrow(&self) -> &Borrowed
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Immutably borrows from an owned value.

### Examples

```rust
use std::borrow::Borrow;

fn check<T: Borrow<str>>(s: T) {
    assert_eq!("Hello", s.borrow());
}

let s = "Hello".to_string();

check(s);

let s = "Hello";

check(s);
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/borrow.rs#L158).
