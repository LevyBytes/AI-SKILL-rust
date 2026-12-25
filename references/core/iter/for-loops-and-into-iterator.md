# `std::iter`: how `for` loops use `IntoIterator`

## `for` loops and `IntoIterator`

Rust's `for` loop syntax is actually sugar for iterators. Here's a basic
example of `for`:

```rust
let values = vec![1, 2, 3, 4, 5];

for x in values {
    println!("{x}");
}
```

This will print the numbers one through five, each on their own line. But
you'll notice something here: we never called anything on our vector to
produce an iterator. What gives?

There's a trait in the standard library for converting something into an
iterator: [`IntoIterator`](into-iterator-trait.md). This trait has one method, [`into_iter`](into-iterator-item-and-into-iter.md#into_iter),
which converts the thing implementing [`IntoIterator`](into-iterator-trait.md) into an iterator.
Let's take a look at that `for` loop again, and what the compiler converts
it into:

```rust
let values = vec![1, 2, 3, 4, 5];

for x in values {
    println!("{x}");
}
```

Rust de-sugars this into:

```rust
let values = vec![1, 2, 3, 4, 5];
{
    let result = match IntoIterator::into_iter(values) {
        mut iter => loop {
            let next;
            match iter.next() {
                Some(val) => next = val,
                None => break,
            };
            let x = next;
            let () = { println!("{x}"); };
        },
    };
    result
}
```

First, we call `into_iter()` on the value. Then, we match on the iterator
that returns, calling [`next`](iterator-trait/advancing/next.md) over and over until we see a `None`. At
that point, we `break` out of the loop, and we're done iterating.

There's one more subtle bit here: the standard library contains an
interesting implementation of [`IntoIterator`](into-iterator-trait.md):

```rust,ignore
impl<I: Iterator> IntoIterator for I
```

In other words, all [`Iterator`](iterator-trait/iterator-trait-and-item.md)s implement [`IntoIterator`](into-iterator-trait.md), by just
returning themselves. This means two things:

1. If you're writing an [`Iterator`](iterator-trait/iterator-trait-and-item.md), you can use it with a `for` loop.
2. If you're creating a collection, implementing [`IntoIterator`](into-iterator-trait.md) for it
   will allow your collection to be used with the `for` loop.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
