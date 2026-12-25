# `try_as_dyn`: why it returns `None` for a type that implements the trait

## Examples of false negatives

Some examples of situations where `try_as_dyn::<T, dyn Trait>` returns `None` in practice even
when `T` implements `Trait`:

* `T`'s impl for `Trait` is lifetime-dependent
* `T`'s impl for `Trait` is a builtin impl (e.g. `dyn Debug` implements `Debug`)
* `T`'s impl for `Trait` has a trait bound which requires transitively reasoning about
lifetime-dependent or builtin impls

This list is not exhaustive. There is some detailed documentation about these limitations at
[https://doc.rust-lang.org/unstable-book/library-features/try-as-dyn.html](../../unstable-features/library-features/try-as-dyn-feature.md) But the gist is
summarized below:

### Lifetime-dependent impls

`try_as_dyn` does not have access to lifetime information, thus it cannot differentiate between
`'static` and other lifetimes and cannot reason about outlives bounds on impls. Thus it cannot
reason about impls that have `'static` lifetimes or outlives bounds of any kind.

The following impls are lifetime-dependent and produce false negatives when used with
`try_as_dyn`:

```rust
# trait Trait<'a, T> {}
# struct Type<'b, U>(&'b U);
# use std::fmt::{Debug, Display};
// impl mentions a 'static lifetime
impl<'a, T: Debug, U: Display> Trait<'a, T> for Type<'static, U> {}
```

```rust
# trait Trait<'a, T> {}
# struct Type<'b, U>(&'b U);
# use std::fmt::{Debug, Display};
// impl contains an outlives bound
impl<'a, 'b, T: Debug, U: Display> Trait<'a, T> for Type<'b, U>
    where 'b: 'a {}
```

Impls that mention a generic parameter more than once are lifetime-dependent and produce false
negatives, even if they don't expressly mention any lifetimes:

```rust
# trait Trait<T> {}
// impl mentions T more than once, creating an implied lifetime dependence
impl<T> Trait<T> for T {}
```

The following impl is lifetime-**independent**, because even though it *mentions* lifetimes,
implementation of the trait is not *conditional* over the lifetimes:

```rust
# trait Trait<'a, T> {}
# struct Type<'b, U>(&'b U);
# use std::fmt::{Debug, Display};
impl<'a, 'b, T: Debug, U: Display> Trait<'a, T> for Type<'b, U> {}
```

Impls without generic parameters at all are also lifetime-independent, as long as they contain
no `'static` lifetimes.

### Builtin impls

Builtin impls (like `impl Debug for dyn Debug`, or automatic implementations of `Send` and
`Sync`) have various obscure rules and often are not fully generic. To simplify reasoning about
what is allowed and what not, all builtin impls are rejected and will neither directly nor
indirectly contribute to a `Some` result.

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L1153).
