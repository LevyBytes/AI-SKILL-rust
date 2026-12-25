# `std::cmp::PartialOrd` trait and the laws of a partial order

## `core::cmp::PartialOrd` trait

```rust
pub trait PartialOrd<Rhs: PointeeSized = Self>: PartialEq<Rhs> + PointeeSized
```

`std::cmp::PartialOrd`, also `core::cmp::PartialOrd`.

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Trait for types that form a [partial order](https://en.wikipedia.org/wiki/Partial_order).

The `lt`, `le`, `gt`, and `ge` methods of this trait can be called using the `<`, `<=`, `>`, and
`>=` operators, respectively.

This trait should **only** contain the comparison logic for a type **if one plans on only
implementing `PartialOrd` but not [`Ord`](../ord-trait/ord-trait-and-corollaries.md)**. Otherwise the comparison logic should be in [`Ord`](../ord-trait/ord-trait-and-corollaries.md)
and this trait implemented with `Some(self.cmp(other))`.

The methods of this trait must be consistent with each other and with those of [`PartialEq`](../partial-eq-trait/partial-eq-trait.md).
The following conditions must hold:

1. `a == b` if and only if `partial_cmp(a, b) == Some(Equal)`.
2. `a < b` if and only if `partial_cmp(a, b) == Some(Less)`
3. `a > b` if and only if `partial_cmp(a, b) == Some(Greater)`
4. `a <= b` if and only if `a < b || a == b`
5. `a >= b` if and only if `a > b || a == b`
6. `a != b` if and only if `!(a == b)`.

Conditions 2–5 above are ensured by the default implementation. Condition 6 is already ensured
by [`PartialEq`](../partial-eq-trait/partial-eq-trait.md).

If [`Ord`](../ord-trait/ord-trait-and-corollaries.md) is also implemented for `Self` and `Rhs`, it must also be consistent with
`partial_cmp` (see the documentation of that trait for the exact requirements). It's easy to
accidentally make them disagree by deriving some of the traits and manually implementing others.

The comparison relations must satisfy the following conditions (for all `a`, `b`, `c` of type
`A`, `B`, `C`):

- **Transitivity**: if `A: PartialOrd<B>` and `B: PartialOrd<C>` and `A: PartialOrd<C>`, then `a < b` and `b < c` implies `a < c`. The same must hold for both `==` and `>`. This must also
  work for longer chains, such as when `A: PartialOrd<B>`, `B: PartialOrd<C>`, `C: PartialOrd<D>`, and `A: PartialOrd<D>` all exist.
- **Duality**: if `A: PartialOrd<B>` and `B: PartialOrd<A>`, then `a < b` if and only if `b > a`.

Note that the `B: PartialOrd<A>` (dual) and `A: PartialOrd<C>` (transitive) impls are not forced
to exist, but these requirements apply whenever they do exist.

[Violating these requirements is a logic error that `unsafe` code must expect](../partial-eq-trait/partial-eq-trait.md).

## Corollaries

The following corollaries follow from the above requirements:

- irreflexivity of `<` and `>`: `!(a < a)`, `!(a > a)`
- transitivity of `>`: if `a > b` and `b > c` then `a > c`
- duality of `partial_cmp`: `partial_cmp(a, b) == partial_cmp(b, a).map(Ordering::reverse)`

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1458).
