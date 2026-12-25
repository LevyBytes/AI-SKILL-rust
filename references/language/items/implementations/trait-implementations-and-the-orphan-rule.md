# Trait implementations: coherence and the orphan rules

r[items.impl.trait]

r[items.impl.trait.intro]
A _trait implementation_ is defined like an inherent implementation except that the optional generic type declarations are followed by a [trait](../traits/traits.md), followed by the keyword `for`, followed by a path to a nominal type.

r[items.impl.trait.implemented-trait]
The trait is known as the _implemented trait_. The implementing type implements the implemented trait.

r[items.impl.trait.def-requirement]
A trait implementation must define all non-default associated items declared by the implemented trait, may redefine default associated items defined by the implemented trait, and cannot define any other items.

r[items.impl.trait.associated-item-path]
The path to the associated items is `<` followed by a path to the implementing type followed by `as` followed by a path to the trait followed by `>` as a path component followed by the associated item's path component.

r[items.impl.trait.safety]
[Unsafe traits](../traits/traits.md#unsafe-traits) require the trait implementation to begin with the `unsafe` keyword.

```rust
# #[derive(Copy, Clone)]
# struct Point {x: f64, y: f64};
# type Surface = i32;
# struct BoundingBox {x: f64, y: f64, width: f64, height: f64};
# trait Shape { fn draw(&self, s: Surface); fn bounding_box(&self) -> BoundingBox; }
# fn do_draw_circle(s: Surface, c: Circle) { }
struct Circle {
    radius: f64,
    center: Point,
}

impl Copy for Circle {}

impl Clone for Circle {
    fn clone(&self) -> Circle { *self }
}

impl Shape for Circle {
    fn draw(&self, s: Surface) { do_draw_circle(s, *self); }
    fn bounding_box(&self) -> BoundingBox {
        let r = self.radius;
        BoundingBox {
            x: self.center.x - r,
            y: self.center.y - r,
            width: 2.0 * r,
            height: 2.0 * r,
        }
    }
}
```

## Trait implementation coherence

r[items.impl.trait.coherence]

r[items.impl.trait.coherence.intro]
A trait implementation is considered incoherent if either the orphan rules check fails or there are overlapping implementation instances.

r[items.impl.trait.coherence.overlapping]
Two trait implementations overlap when there is a non-empty intersection of the traits the implementation is for, the implementations can be instantiated with the same type. 

### Orphan rules

r[items.impl.trait.orphan-rule]

r[items.impl.trait.orphan-rule.intro]
The *orphan rule* states that a trait implementation is only allowed if either the trait or at least one of the types in the implementation is defined in the current crate. It prevents conflicting trait implementations across different crates and is key to ensuring coherence.

An orphan implementation is one that implements a foreign trait for a foreign type. If these were freely allowed, two crates could implement the same trait for the same type in incompatible ways, creating a situation where adding or updating a dependency could break compilation due to conflicting implementations.

The orphan rule enables library authors to add new implementations to their traits without fear that they'll break downstream code. Without these restrictions, a library couldn't add an implementation like `impl<T: Display> MyTrait for T` without potentially conflicting with downstream implementations.

r[items.impl.trait.orphan-rule.def]
Given `impl<P1..=Pn> Trait<T1..=Tn> for T0`, an `impl` is valid only if at least one of the following is true:

- `Trait` is a [local trait](../../appendices/glossary/traits-bounds-dispatch-and-coherence.md#local-trait)
- All of
  - At least one of the types `T0..=Tn` must be a [local type](../../appendices/glossary/traits-bounds-dispatch-and-coherence.md#local-type). Let `Ti` be the first such type.
  - No [uncovered type](../../appendices/glossary/traits-bounds-dispatch-and-coherence.md#uncovered-type) parameters `P1..=Pn` may appear in `T0..Ti` (excluding `Ti`)

r[items.impl.trait.uncovered-param]
Only the appearance of *uncovered* type parameters is restricted.

r[items.impl.trait.fundamental]
Note that for the purposes of coherence, [fundamental types](../../appendices/glossary/traits-bounds-dispatch-and-coherence.md#fundamental-type-constructors) are special. The `T` in `Box<T>` is not considered covered, and `Box<LocalType>` is considered local.

Source: [`implementations`](https://doc.rust-lang.org/1.100.1/reference/items/implementations.html#trait-implementations).
