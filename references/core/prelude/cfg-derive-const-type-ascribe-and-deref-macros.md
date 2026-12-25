# Unstable macros of the prelude: `cfg_accessible`, `cfg_eval`, `derive_const`, `define_opaque`, `type_ascribe` and `deref`

## `cfg_accessible!`

```rust
#[cfg_accessible]
```

`core::prelude::v1::cfg_accessible`. Nightly-only: `cfg_accessible`.

Keeps the item it's applied to if the passed path is accessible, and removes it otherwise.

## `cfg_eval!`

```rust
#[cfg_eval]
```

`core::prelude::v1::cfg_eval`. Nightly-only: `cfg_eval`.

Expands all `#[cfg]` and `#[cfg_attr]` attributes in the code fragment it's applied to.

## `derive_const!`

```rust
#[derive_const]
```

`core::prelude::v1::derive_const`. Nightly-only: `derive_const`.

Attribute macro used to apply derive macros for implementing traits
in a const context.

See [the reference](../../language/attributes/the-derive-attribute.md) for more info.

## `define_opaque!`

```rust
#[define_opaque]
```

`core::prelude::v1::define_opaque`. Nightly-only: `type_alias_impl_trait`.

Provide a list of type aliases and other opaque-type-containing type definitions
to an item with a body. This list will be used in that body to define opaque
types' hidden types.
Can only be applied to things that have bodies.

## `type_ascribe!`

```rust
pub macro type_ascribe($expr:expr, $ty:ty) {
    ...
}
```

`std::prelude::v1::type_ascribe`, also `core::prelude::v1::type_ascribe`. Nightly-only: `type_ascription`.

Unstable placeholder for type ascription.

## `deref!`

```rust
pub macro deref($pat:pat) {
    ...
}
```

`std::prelude::v1::deref`, also `core::prelude::v1::deref`. Nightly-only: `deref_patterns`.

Unstable placeholder for deref patterns.

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1880).
