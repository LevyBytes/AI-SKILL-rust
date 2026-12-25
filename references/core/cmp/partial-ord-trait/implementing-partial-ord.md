# `PartialOrd`: implementing it by hand

## How can I implement `PartialOrd`?

`PartialOrd` only requires implementation of the [`partial_cmp`](partial-cmp.md) method, with the others
generated from default implementations.

However it remains possible to implement the others separately for types which do not have a
total order. For example, for floating point numbers, `NaN < 0 == false` and `NaN >= 0 == false`
(cf. IEEE 754-2008 section 5.11).

`PartialOrd` requires your type to be [`PartialEq`](../partial-eq-trait/partial-eq-trait.md).

If your type is [`Ord`](../ord-trait/ord-trait-and-corollaries.md), you can implement [`partial_cmp`](partial-cmp.md) by using [`cmp`](../ord-trait/cmp.md):

```rust
use std::cmp::Ordering;

struct Person {
    id: u32,
    name: String,
    height: u32,
}

impl PartialOrd for Person {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

impl Ord for Person {
    fn cmp(&self, other: &Self) -> Ordering {
        self.height.cmp(&other.height)
    }
}

impl PartialEq for Person {
    fn eq(&self, other: &Self) -> bool {
        self.height == other.height
    }
}

impl Eq for Person {}
```

You may also find it useful to use [`partial_cmp`](partial-cmp.md) on your type's fields. Here is an example of
`Person` types who have a floating-point `height` field that is the only field to be used for
sorting:

```rust
use std::cmp::Ordering;

struct Person {
    id: u32,
    name: String,
    height: f64,
}

impl PartialOrd for Person {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        self.height.partial_cmp(&other.height)
    }
}

impl PartialEq for Person {
    fn eq(&self, other: &Self) -> bool {
        self.height == other.height
    }
}
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1458).
