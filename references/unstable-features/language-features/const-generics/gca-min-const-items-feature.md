# `gca_min_const_items` language feature: the `gca!` macro and direct const items

## gca_min_const_items

Enables the generic const args MVP (paths to direct const items and constructors for ADTs and primitives).

The tracking issue for this feature is: [#132980](https://github.com/rust-lang/rust/issues/132980)

Warning: This feature is incomplete; its design and syntax may change.

This feature acts as a minimal alternative to [generic_const_exprs](generic-const-exprs-feature.md) that allows a smaller subset of functionality,
and uses a different approach for implementation. It is intentionally more restrictive, which helps with avoiding edge
cases that make the `generic_const_exprs` hard to implement properly. See [Feature background](https://github.com/rust-lang/project-const-generics/blob/main/documents/min_const_generics_plan.md)
for more details.

Related features: [gca_macroless_args](gca-macroless-args-feature.md), [gca_const_items](gca-const-items-feature.md), [generic_const_items](generic-const-items-feature.md).

## `gca!` macro

This feature introduces a new macro: `gca!`.

When an expression is used as a generic argument, it is typically lowered as an "anon const", which is an expression
that is opaque to the type system and cannot contain generics. Using `gca!` instead represents the
expression "directly", i.e. without an anon const, in a way that is visible to the type system.

(Note that plain paths to generic parameters are always represented directly, without `gca!`, as this
already works on stable)

See [gca_macroless_args](gca-macroless-args-feature.md) as a feature to disable the requirement of writing `gca!`.

## direct const items

This feature introduces a new item kind: consts with a `gca!` right-hand side.
Constants with a direct right-hand side are allowed to be used in type contexts, e.g.:

```compile_fail
#![allow(incomplete_features)]
#![feature(gca_min_const_items)]

const X: usize = core::gca!(1);
const Y: usize = 1;

struct Foo {
    good_arr: [(); core::gca!(X)], // Allowed
    bad_arr: [(); core::gca!(Y)], // Will not compile
}
```

Source: [`gca-min-const-items`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/gca-min-const-items.html).
