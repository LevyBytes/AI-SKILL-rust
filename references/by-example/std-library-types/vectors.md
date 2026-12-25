# Vectors

Vectors are re-sizable arrays. Like slices, their size is not known at compile
time, but they can grow or shrink at any time. A vector is represented using
3 parameters:

- pointer to the data
- length
- capacity

The capacity indicates how much memory is reserved for the vector. The vector
can grow as long as the length is smaller than the capacity. When this threshold
needs to be surpassed, the vector is reallocated with a larger capacity.

The full example is in [vectors-example.rs](../../../assets/by-example/vectors-example.rs), 50 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

More `Vec` methods can be found under the
[std::vec](../../alloc/vec-macro.md) module

Source: [`vec`](https://doc.rust-lang.org/1.100.1/rust-by-example/std/vec.html).
