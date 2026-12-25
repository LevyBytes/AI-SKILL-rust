# `Ord`: implementing it by hand, and incorrect implementations

## How can I implement `Ord`?

`Ord` requires that the type also be [`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md), [`PartialEq`](../partial-eq-trait/partial-eq-trait.md), and [`Eq`](../eq-trait-and-derive.md).

Because `Ord` implies a stronger ordering relationship than [`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md), and both `Ord` and
[`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md) must agree, you must choose how to implement `Ord` **first**. You can choose to
derive it, or implement it manually. If you derive it, you should derive all four traits. If you
implement it manually, you should manually implement all four traits, based on the
implementation of `Ord`.

Here's an example where you want to define the `Character` comparison by `health` and
`experience` only, disregarding the field `mana`:

```rust
use std::cmp::Ordering;

struct Character {
    health: u32,
    experience: u32,
    mana: f32,
}

impl Ord for Character {
    fn cmp(&self, other: &Self) -> Ordering {
        self.experience
            .cmp(&other.experience)
            .then(self.health.cmp(&other.health))
    }
}

impl PartialOrd for Character {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

impl PartialEq for Character {
    fn eq(&self, other: &Self) -> bool {
        self.health == other.health && self.experience == other.experience
    }
}

impl Eq for Character {}
```

If all you need is to `slice::sort` a type by a field value, it can be simpler to use
`slice::sort_by_key`.

## Examples of incorrect `Ord` implementations

The full example is in [implementing-ord-example.rs](../../../../assets/core/implementing-ord-example.rs), 47 lines.

The full example is in [implementing-ord-example-two.rs](../../../../assets/core/implementing-ord-example-two.rs), 57 lines.

The documentation of [`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md) contains further examples, for example it's wrong for
[`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md) and [`PartialEq`](../partial-eq-trait/partial-eq-trait.md) to disagree.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1045).
