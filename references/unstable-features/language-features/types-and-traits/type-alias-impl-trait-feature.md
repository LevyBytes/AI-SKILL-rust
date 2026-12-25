# `type_alias_impl_trait` language feature: naming a hidden type

The tracking issue for this feature is: [#63063](https://github.com/rust-lang/rust/issues/63063)

> This feature is not to be confused with [`trait_alias`](trait-alias-feature.md) or [`impl_trait_in_assoc_type`](types-and-traits-features.md).

## What is `impl Trait`?

`impl Trait` in return position is useful for declaring types that are constrained by traits, but whose concrete type should be hidden:

```rust
use std::fmt::Debug;

fn new() -> impl Debug {
    42
}

fn main() {
    let thing = new();
    // What actually is a `thing`?
    // No idea but we know it implements `Debug`, so we can debug print it
    println!("{thing:?}");
}
```

See the [reference](../../../language/type-system/types/impl-trait-type/abstract-return-types.md#abstract-return-types) for more information about `impl Trait` in return position.

## `type_alias_impl_trait`

However, we might want to use an `impl Trait` in multiple locations but actually use the same concrete type everywhere while keeping it hidden.
This can be useful in libraries where you want to hide implementation details.

The `#[define_opaque]` attribute must be used to explicitly list opaque items constrained by the item it's on.

```rust
#![feature(type_alias_impl_trait)]
# #![allow(unused_variables, dead_code)]
trait Trait {}

struct MyType;

impl Trait for MyType {}

type Alias = impl Trait;

#[define_opaque(Alias)] // To constrain the type alias to `MyType`
fn new() -> Alias {
    MyType
}

#[define_opaque(Alias)] // So we can name the concrete type inside this item
fn main() {
    let thing: MyType = new();
}

// It can be a part of a struct too
struct HaveAlias {
    stuff: String,
    thing: Alias,
}
```

In this example, the concrete type referred to by `Alias` is guaranteed to be the same wherever `Alias` occurs.

> Originally this feature included type aliases as an associated type of a trait. In [#110237](https://github.com/rust-lang/rust/pull/110237) this was split off to [`impl_trait_in_assoc_type`](types-and-traits-features.md).

Source: [`type-alias-impl-trait`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/type-alias-impl-trait.html).
