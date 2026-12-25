# Primitive type `tuple`: length, element types, access by position and examples

Primitive type `tuple`.

Stable since 1.0.0.

A finite heterogeneous sequence, `(T, U, ..)`.

Let's cover each of those in turn:

Tuples are *finite*. In other words, a tuple has a length. Here's a tuple
of length `3`:

```rust
("hello", 5, 'c');
```

'Length' is also sometimes called 'arity' here; each tuple of a different
length is a different, distinct type.

Tuples are *heterogeneous*. This means that each element of the tuple can
have a different type. In that tuple above, it has the type:

```rust
# let _:
(&'static str, i32, char)
# = ("hello", 5, 'c');
```

Tuples are a *sequence*. This means that they can be accessed by position;
this is called 'tuple indexing', and it looks like this:

```rust
let tuple = ("hello", 5, 'c');

assert_eq!(tuple.0, "hello");
assert_eq!(tuple.1, 5);
assert_eq!(tuple.2, 'c');
```

The sequential nature of the tuple applies to its implementations of various
traits. For example, in [`PartialOrd`](../../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) and [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md), the elements are compared
sequentially until the first non-equal set is found.

For more about tuples, see [the book](../../../book/common-programming-concepts/data-types/the-tuple-type.md#the-tuple-type).

## Examples

Basic usage:

```rust
let tuple = ("hello", 5, 'c');

assert_eq!(tuple.0, "hello");
```

Tuples are often used as a return type when you want to return more than
one value:

```rust
fn calculate_point() -> (i32, i32) {
    // Don't do a calculation, that's not the point of the example
    (4, 5)
}

let point = calculate_point();

assert_eq!(point.0, 4);
assert_eq!(point.1, 5);

// Combining this with patterns can be nicer.

let (x, y) = calculate_point();

assert_eq!(x, 4);
assert_eq!(y, 5);
```

Homogeneous tuples can be created from arrays of appropriate length:

```rust
let array: [u32; 3] = [1, 2, 3];
let tuple: (u32, u32, u32) = array.into();
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1116).
