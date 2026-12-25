# `core::random`: `Rng` and `Distribution`

## `random` module

Module `core::random`. Nightly-only: `random`.

Random value generation.

## `Rng` trait

```rust
pub trait Rng
```

`std::random::Rng`, also `core::random::Rng`. Nightly-only: `random`.

A source of randomness.

### `fill_bytes`

```rust
fn fill_bytes(&mut self, bytes: &mut [u8])
```

Required. Nightly-only: `random`.

Fills `bytes` with random bytes.

Note that calling `fill_bytes` multiple times is not equivalent to calling `fill_bytes` once
with a larger buffer. An `Rng` is allowed to return different bytes for those two cases. For
instance, this allows an `Rng` to generate a word at a time and throw part of it away if not
needed.

#### Implementation for `&'a mut R`

```rust
impl<'a, R: Rng + ?Sized> Rng for &'a mut R
```

Nightly-only: `random`.

Implements `Rng` for mutable references to random number generators by
forwarding all methods to the referenced generator.

## `Distribution` trait

```rust
pub trait Distribution<T>
```

`std::random::Distribution`, also `core::random::Distribution`. Nightly-only: `random`.

A trait representing a distribution of random values for a type.

### `sample`

```rust
fn sample(&self, source: &mut (impl Rng + ?Sized)) -> T
```

Required. Nightly-only: `random`.

Samples a random value from the distribution, using the specified random source.

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/random.rs).
