# Closures That Capture Their Environment in `filter`

Many iterator adapters take closures as arguments, and commonly the closures
we’ll specify as arguments to iterator adapters will be closures that capture
their environment.

For this example, we’ll use the `filter` method that takes a closure. The
closure gets an item from the iterator and returns a `bool`. If the closure
returns `true`, the value will be included in the iterator produced by
`filter`. If the closure returns `false`, the value won’t be included.

In Listing 13-16, we use `filter` with a closure that captures the `shoe_size`
variable from its environment to iterate over a collection of `Shoe` struct
instances. It will return only shoes that are the specified size.

Filename: src/lib.rs

The full example is in [closures-that-capture-their-environment-example.rs](../../../assets/book/closures-that-capture-their-environment-example.rs), 48 lines. It is marked `noplayground` upstream.

Listing 13-16: Using the `filter` method with a closure that captures `shoe_size`

The `shoes_in_size` function takes ownership of a vector of shoes and a shoe
size as parameters. It returns a vector containing only shoes of the specified
size.

In the body of `shoes_in_size`, we call `into_iter` to create an iterator that
takes ownership of the vector. Then, we call `filter` to adapt that iterator
into a new iterator that only contains elements for which the closure returns
`true`.

The closure captures the `shoe_size` parameter from the environment and
compares the value with each shoe’s size, keeping only shoes of the size
specified. Finally, calling `collect` gathers the values returned by the
adapted iterator into a vector that’s returned by the function.

The test shows that when we call `shoes_in_size`, we get back only shoes that
have the same size as the value we specified.

Source: [`ch13-02`](https://doc.rust-lang.org/1.100.1/book/ch13-02-iterators.html#closures-that-capture-their-environment).
