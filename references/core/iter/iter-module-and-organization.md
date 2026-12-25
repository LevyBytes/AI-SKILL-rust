# `std::iter` module and how it is organized

## `std::iter` module

Module `std::iter`, also `core::iter`.

Stable since 1.0.0.

Composable external iteration.

If you've found yourself with a collection of some kind, and needed to
perform an operation on the elements of said collection, you'll quickly run
into 'iterators'. Iterators are heavily used in idiomatic Rust code, so
it's worth becoming familiar with them.

Before explaining more, let's talk about how this module is structured:

## Organization

This module is largely organized by type:

* Traits are the core portion: these traits define what kind of iterators
  exist and what you can do with them. The methods of these traits are worth
  putting some extra study time into.
* Functions provide some helpful ways to create some basic iterators.
* Structs are often the return types of the various methods on this
  module's traits. You'll usually want to look at the method that creates
  the `struct`, rather than the `struct` itself. For more detail about why,
  see '[Implementing Iterator](iterator-trait-and-implementing-one.md#implementing-iterator)'.

That's it! Let's dig into iterators.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
