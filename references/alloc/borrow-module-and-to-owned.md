# `std::borrow` module and the `ToOwned` trait

## `borrow` module

Module `std::borrow`, also `alloc::borrow`. Stable since 1.0.0.

A module for working with borrowed data.

## `ToOwned` trait

```rust
pub trait ToOwned
```

`std::borrow::ToOwned`, also `alloc::borrow::ToOwned`. Stable since 1.0.0.

A generalization of `Clone` to borrowed data.

Some types make it possible to go from borrowed to owned, usually by
implementing the `Clone` trait. But `Clone` works only for going from `&T`
to `T`. The `ToOwned` trait generalizes `Clone` to construct owned data
from any borrow of a given type.

### `Owned`

```rust
type Owned: Borrow<Self>
```

Required. Stable since 1.0.0.

The resulting type after obtaining ownership.

### `to_owned`

```rust
#[must_use = "cloning is often expensive and is not expected to have side effects"]
fn to_owned(&self) -> Self::Owned
```

Required. Stable since 1.0.0.

Creates owned data from borrowed data, usually by cloning.

#### Examples

Basic usage:

```rust
let s: &str = "a";
let ss: String = s.to_owned();

let v: &[i32] = &[1, 2];
let vv: Vec<i32> = v.to_owned();
```

### `clone_into`

```rust
fn clone_into(&self, target: &mut Self::Owned)
```

Provided. Stable since 1.63.0.

Uses borrowed data to replace owned data, usually by cloning.

This is borrow-generalized version of [`Clone::clone_from`](../core/clone/clone-trait/clone-and-clone-from.md).

#### Examples

Basic usage:

```rust
let mut s: String = String::new();
"hello".clone_into(&mut s);

let mut v: Vec<i32> = Vec::new();
[1, 2][..].clone_into(&mut v);
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs).
