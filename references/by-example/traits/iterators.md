# Iterators: implementing `next` for a Fibonacci sequence

The [`Iterator`](../../core/iter/iterator-trait/iterator-trait-and-item.md) trait is used to implement iterators over collections
such as arrays.

The trait requires only a method to be defined for the `next` element,
which may be manually defined in an `impl` block or automatically
defined (as in arrays and ranges).

As a point of convenience for common situations, the `for` construct
turns some collections into iterators using the [`.into_iter()`](../../core/iter/into-iterator-trait.md) method.

The full example is in [iterators-example.rs](../../../assets/by-example/iterators-example.rs), 72 lines. It is marked `editable` upstream.

Source: [`iter`](https://doc.rust-lang.org/1.100.1/rust-by-example/trait/iter.html).
