# `std::iter::Extend` trait

```rust
pub trait Extend<T>
```

`std::iter::Extend`, also `core::iter::Extend`. Stable since 1.0.0.

Extend a collection with the contents of an iterator.

Iterators produce a series of values, and collections can also be thought
of as a series of values. The `Extend` trait bridges this gap, allowing you
to extend a collection by including the contents of that iterator. When
extending a collection with an already existing key, that entry is updated
or, in the case of collections that permit multiple entries with equal
keys, that entry is inserted.

## Examples

Basic usage:

```rust
// You can extend a String with some chars:
let mut message = String::from("The first three letters are: ");

message.extend(&['a', 'b', 'c']);

assert_eq!("abc", &message[29..32]);
```

Implementing `Extend`:

The full example is in [extend-trait-example.rs](../../../assets/core/extend-trait-example.rs), 43 lines.

## `extend`

```rust
fn extend<I: IntoIterator<Item = T>>(&mut self, iter: I)
```

Required. Stable since 1.0.0.

Extends a collection with the contents of an iterator.

As this is the only required method for this trait, the [trait-level](#extend) docs
contain more details.

### Examples

```rust
// You can extend a String with some chars:
let mut message = String::from("abc");

message.extend(['d', 'e', 'f'].iter());

assert_eq!("abcdef", &message);
```

## `extend_one`

```rust
fn extend_one(&mut self, item: T)
```

Provided. Nightly-only: `extend_one`.

Extends a collection with exactly one element.

## `extend_reserve`

```rust
fn extend_reserve(&mut self, additional: usize)
```

Provided. Nightly-only: `extend_one`.

Reserves capacity in a collection for the given number of additional elements.

The default implementation does nothing.

Source: [`collect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/collect.rs#L397).
