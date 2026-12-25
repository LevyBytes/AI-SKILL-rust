# `auto_traits` language feature: defining an auto trait, its items and supertraits

## `auto_traits`

The tracking issue for this feature is [#13231](https://github.com/rust-lang/rust/issues/13231)

The `auto_traits` feature gate allows you to define auto traits.

Auto traits, like [`Send`](../../../core/marker/send-trait.md) or [`Sync`](../../../core/marker/sync-trait.md) in the standard library, are marker traits
that are automatically implemented for every type, unless the type, or a type it contains,
has explicitly opted out via a negative impl. (Negative impls are separately controlled
by the `negative_impls` feature.)

```rust,ignore (partial-example)
impl !Trait for Type {}
```

Example:

```rust
#![feature(negative_impls)]
#![feature(auto_traits)]

auto trait Valid {}

struct True;
struct False;

impl !Valid for False {}

struct MaybeValid<T>(T);

fn must_be_valid<T: Valid>(_t: T) { }

fn main() {
    // works
    must_be_valid( MaybeValid(True) );

    // compiler error - trait bound not satisfied
    // must_be_valid( MaybeValid(False) );
}
```

## Items

Auto traits cannot have any trait items, such as methods or associated types. This ensures that we can generate default implementations.

## Supertraits

Auto traits cannot have supertraits. This is for soundness reasons, as the interaction of coinduction with implied bounds is difficult to reconcile.

Source: [`auto-traits`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/auto-traits.html).
