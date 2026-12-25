# Primitive type `never`: implementing traits for `!`

## Implementing traits for `!`

At first glance there is no reason to implement any traits for `!`. Many trait methods take
`self` as an argument, so calling them on `!` is impossible.

However, when `!` is used as a generic argument, it must still satisfy any trait bounds imposed
on it. For example, `Result<T, E>` implements [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) if both `T` and `E` also implement it.
In order for `Result<T, !>` to implement `Clone`, `!` must do so as well.

In general, if a trait only has methods taking a `self` parameter (or `&self`, or an argument
of type `Self`, etc.), consider implementing it for !. In such cases the implementation is
trivial, thanks to never-to-any coercion. As an example, take the [`Debug`](../../fmt/debug-trait/debug-trait.md) trait:

```rust
# use std::fmt;
# trait Debug {
#     fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result;
# }
impl Debug for ! {
    fn fmt(&self, _: &mut fmt::Formatter<'_>) -> fmt::Result {
        // we can dereference `self` (which has type `&!`) to get `!`,
        // which then coerces to `fmt::Result`
        *self
    }
}
```

On the other hand, one trait which would not be appropriate to implement for `!` is [`Default`](../../default-trait/default-trait.md):

```rust
trait Default {
    fn default() -> Self;
}
```

Since `!` has no values, it has no default value either. There is no meaningful implementation
for `default`, since it would have to return `!` -- in other words it would need to diverge.
While one *could* write an implementation using `panic!` or an infinite loop, or something
alike, that would not be useful.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
