# Associated items: The Problem and Associated types

## Associated items

"Associated Items" refers to a set of rules pertaining to [`item`](../../language/items/items.md)s
of various types. It is an extension to `trait` generics, and allows
`trait`s to internally define new items.

One such item is called an *associated type*, providing simpler usage
patterns when the `trait` is generic over its container type.

### See also:

[RFC](https://github.com/rust-lang/rfcs/blob/master/text/0195-associated-items.md)

## The Problem

A `trait` that is generic over its container type has type specification
requirements - users of the `trait` *must* specify all of its generic types.

In the example below, the `Contains` `trait` allows the use of the generic
types `A` and `B`. The trait is then implemented for the `Container` type,
specifying `i32` for `A` and `B` so that it can be used with `fn difference()`.

Because `Contains` is generic, we are forced to explicitly state *all* of the
generic types for `fn difference()`. In practice, we want a way to express that
`A` and `B` are determined by the *input* `C`. As you will see in the next
section, associated types provide exactly that capability.

The full example is in [associated-types-example.rs](../../../assets/by-example/associated-types-example.rs), 44 lines. It is marked `editable` upstream.

### See also:

[`struct`s](../custom-types/structures.md), and [`trait`s](../traits/traits.md)

## Associated types

The use of "Associated types" improves the overall readability of code
by moving inner types locally into a trait as *output* types. Syntax
for the `trait` definition is as follows:

```rust
// `A` and `B` are defined in the trait via the `type` keyword.
// (Note: `type` in this context is different from `type` when used for
// aliases).
trait Contains {
    type A;
    type B;

    // Updated syntax to refer to these new types generically.
    fn contains(&self, _: &Self::A, _: &Self::B) -> bool;
}
```

Note that functions that use the `trait` `Contains` are no longer required
to express `A` or `B` at all:

```rust,ignore
// Without using associated types
fn difference<A, B, C>(container: &C) -> i32 where
    C: Contains<A, B> { ... }

// Using associated types
fn difference<C: Contains>(container: &C) -> i32 { ... }
```

Let's rewrite the example from the previous section using associated types:

The full example is in [associated-types-example-two.rs](../../../assets/by-example/associated-types-example-two.rs), 50 lines. It is marked `editable` upstream.

Source: [`assoc_items`](https://doc.rust-lang.org/1.100.1/rust-by-example/generics/assoc_items.html), [`the_problem`](https://doc.rust-lang.org/1.100.1/rust-by-example/generics/assoc_items/the_problem.html), [`types`](https://doc.rust-lang.org/1.100.1/rust-by-example/generics/assoc_items/types.html).
