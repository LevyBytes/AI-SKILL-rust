# `type_alias_impl_trait` language feature: the alias as an argument type

## `type_alias_impl_trait` in argument position.

Note that using `Alias` as an argument type is *not* the same as argument-position `impl Trait`, as `Alias` refers to a unique type, whereas the concrete type for argument-position `impl Trait` is chosen by the caller.

```rust
# #![feature(type_alias_impl_trait)]
# #![allow(unused_variables)]
# pub mod x {
# pub trait Trait {}
#
# struct MyType;
#
# impl Trait for MyType {}
#
# pub type Alias = impl Trait;
#
# #[define_opaque(Alias)]
# pub fn new() -> Alias {
#     MyType
# }
# }
# use x::*;
// this...
pub fn take_alias(x: Alias) {
    // ...
}

// ...is *not* the same as
pub fn take_impl(x: impl Trait) {
    // ...
}
# fn main(){}
```

```rust,compile_fail,E0308
// a user's crate using the trait and type alias
struct UserType;
impl Trait for UserType {}

let x = UserType;
take_alias(x);
// ERROR expected opaque type, found `UserType`
// this function *actually* takes a `MyType` as is constrained in `new`

let x = UserType;
take_impl(x);
// OK

let x = new();
take_alias(x);
// OK

let x = new();
take_impl(x);
// OK
```

Note that the user cannot use `#[define_opaque(Alias)]` to reify the opaque type because only the crate where the type alias is declared may do so. But if this happened in the same crate and the opaque type was reified, they'd get a familiar error: "expected `MyType`, got `UserType`".

Source: [`type-alias-impl-trait`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/type-alias-impl-trait.html).
