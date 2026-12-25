# `trait` keyword

A common interface for a group of types.

A `trait` is like an interface that data types can implement. When a type
implements a trait it can be treated abstractly as that trait using generics
or trait objects.

Traits can be made up of three varieties of associated items:

- functions and methods
- types
- constants

Traits may also contain additional type parameters. Those type parameters
or the trait itself can be constrained by other traits.

Traits can serve as markers or carry other logical semantics that
aren't expressed through their items. When a type implements that
trait it is promising to uphold its contract. [`Send`](../../core/marker/send-trait.md) and [`Sync`](../../core/marker/sync-trait.md) are two
such marker traits present in the standard library.

See the [Reference](../../language/items/traits/traits.md) for a lot more information on traits.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1765).
