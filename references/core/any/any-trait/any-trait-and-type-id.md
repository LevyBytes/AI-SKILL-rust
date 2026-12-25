# `std::any::Any` trait and its `type_id` method

## `std::any::Any` trait

```rust
pub trait Any: 'static
```

`std::any::Any`, also `core::any::Any`.

Stable since 1.0.0.

A trait to emulate dynamic typing.

Most types implement `Any`. However, any type which contains a non-`'static` reference does not.
See the [module-level documentation](../any-module.md) for more details.

## `type_id`

```rust
fn type_id(&self) -> TypeId
```

Required. Stable since 1.34.0.

Gets the `TypeId` of `self`.

If called on a `dyn Any` trait object
(or a trait object of a subtrait of `Any`),
this returns the `TypeId` of the underlying
concrete type, not that of `dyn Any` itself.

### Examples

```rust
use std::any::{Any, TypeId};

fn is_string(s: &dyn Any) -> bool {
    TypeId::of::<String>() == s.type_id()
}

assert_eq!(is_string(&0), false);
assert_eq!(is_string(&"cookie monster".to_string()), true);
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L116).
