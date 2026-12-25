# `std::collections::hash_map::DefaultHasher` struct

```rust
pub struct DefaultHasher(/* private fields */);
```

`std::collections::hash_map::DefaultHasher`, also `std::hash::DefaultHasher`. Stable since 1.7.0.

The default [`Hasher`](../../../core/hash/hasher-trait/hasher-trait.md) used by [`RandomState`](random-state-struct.md).

The internal algorithm is not specified, and so it and its hashes should
not be relied upon over releases.

## `new`

```rust
#[must_use]
pub fn new() -> DefaultHasher
```

`impl DefaultHasher`. Stable since 1.13.0; const is nightly-only: `const_default`.

Creates a new `DefaultHasher`.

This hasher is not guaranteed to be the same as all other
`DefaultHasher` instances, but is the same as all other `DefaultHasher`
instances created through `new` or `default`.

## `Default` for `DefaultHasher`

```rust
impl Default for DefaultHasher {
    fn default() -> DefaultHasher;
}
```

Stable since 1.13.0; const is nightly-only: `const_default`.

Creates a new `DefaultHasher` using [`new`](#new).
See its documentation for more.

## Trait implementations

```rust
impl Clone for DefaultHasher
impl Debug for DefaultHasher
impl Default for DefaultHasher
impl Hasher for DefaultHasher
```

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/hash/random.rs#L94).
