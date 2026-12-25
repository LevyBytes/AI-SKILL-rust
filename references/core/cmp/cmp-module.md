# `std::cmp` module: which trait or function does what

Module `std::cmp`, also `core::cmp`. Stable since 1.0.0.

Utilities for comparing and ordering values.

This module contains various tools for comparing and ordering values. In
summary:

* [`PartialEq<Rhs>`](partial-eq-trait/partial-eq-trait.md) overloads the `==` and `!=` operators. In cases where
  `Rhs` (the right hand side's type) is `Self`, this trait corresponds to a
  partial equivalence relation.
* [`Eq`](eq-trait-and-derive.md) indicates that the overloaded `==` operator corresponds to an
  equivalence relation.
* [`Ord`](ord-trait/ord-trait-and-corollaries.md) and [`PartialOrd`](partial-ord-trait/partial-ord-trait-and-corollaries.md) are traits that allow you to define total and
  partial orderings between values, respectively. Implementing them overloads
  the `<`, `<=`, `>`, and `>=` operators.
* [`Ordering`](ordering-enum/ordering-enum.md) is an enum returned by the main functions of [`Ord`](ord-trait/ord-trait-and-corollaries.md) and
  [`PartialOrd`](partial-ord-trait/partial-ord-trait-and-corollaries.md), and describes an ordering of two values (less, equal, or
  greater).
* [`Reverse`](reverse-struct.md) is a struct that allows you to easily reverse an ordering.
* [`max`](ord-trait/max-and-min.md#max) and [`min`](ord-trait/max-and-min.md#min) are functions that build off of [`Ord`](ord-trait/ord-trait-and-corollaries.md) and allow you
  to find the maximum or minimum of two values.

For more details, see the respective documentation of each item in the list.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs).
