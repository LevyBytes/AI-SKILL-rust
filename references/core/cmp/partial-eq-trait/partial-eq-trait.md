# `std::cmp::PartialEq` trait

`std::cmp::PartialEq`, also `core::cmp::PartialEq`.

```rust
pub trait PartialEq<Rhs: PointeeSized = Self>: PointeeSized
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Trait for comparisons using the equality operator.

Implementing this trait for types provides the `==` and `!=` operators for
those types.

`x.eq(y)` can also be written `x == y`, and `x.ne(y)` can be written `x != y`.
We use the easier-to-read infix notation in the remainder of this documentation.

This trait allows for comparisons using the equality operator, for types
that do not have a full equivalence relation. For example, in floating point
numbers `NaN != NaN`, so floating point types implement `PartialEq` but not
[`Eq`](../eq-trait-and-derive.md). Formally speaking, when `Rhs == Self`, this trait corresponds
to a [partial equivalence relation](https://en.wikipedia.org/wiki/Partial_equivalence_relation).

Implementations must ensure that `eq` and `ne` are consistent with each other:

- `a != b` if and only if `!(a == b)`.

The default implementation of `ne` provides this consistency and is almost
always sufficient. It should not be overridden without very good reason.

If [`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md) or [`Ord`](../ord-trait/ord-trait-and-corollaries.md) are also implemented for `Self` and `Rhs`, their methods must also
be consistent with `PartialEq` (see the documentation of those traits for the exact
requirements). It's easy to accidentally make them disagree by deriving some of the traits and
manually implementing others.

The equality relation `==` must satisfy the following conditions
(for all `a`, `b`, `c` of type `A`, `B`, `C`):

- **Symmetry**: if `A: PartialEq<B>` and `B: PartialEq<A>`, then **`a == b`
  implies `b == a`**; and

- **Transitivity**: if `A: PartialEq<B>` and `B: PartialEq<C>` and `A: PartialEq<C>`, then **`a == b` and `b == c` implies `a == c`**.
  This must also work for longer chains, such as when `A: PartialEq<B>`, `B: PartialEq<C>`,
  `C: PartialEq<D>`, and `A: PartialEq<D>` all exist.

Note that the `B: PartialEq<A>` (symmetric) and `A: PartialEq<C>`
(transitive) impls are not forced to exist, but these requirements apply
whenever they do exist.

Violating these requirements is a logic error. The behavior resulting from a logic error is not
specified, but users of the trait must ensure that such logic errors do *not* result in
undefined behavior. This means that `unsafe` code **must not** rely on the correctness of these
methods.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L253).
