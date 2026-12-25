# `Assume`: `NOTHING`, `ALIGNMENT`, `LIFETIMES`, `SAFETY` and `VALIDITY`

## `NOTHING`

```rust
pub const NOTHING: Self
```

`impl Assume`. Nightly-only: `transmutability`.

With this, [`TransmuteFrom`](../transmute-from-trait.md) does not assume you have ensured any safety
obligations are met, and relies only upon its own analysis to (dis)prove
transmutability.

## `ALIGNMENT`

```rust
pub const ALIGNMENT: Self
```

`impl Assume`. Nightly-only: `transmutability`.

With this, [`TransmuteFrom`](../transmute-from-trait.md) assumes only that you have ensured that
references in the transmuted value satisfy the alignment requirements of
their referent types. See [`Assume::alignment`](assume-struct-and-fields.md) for examples.

## `LIFETIMES`

```rust
pub const LIFETIMES: Self
```

`impl Assume`. Nightly-only: `transmutability`.

With this, [`TransmuteFrom`](../transmute-from-trait.md) assumes only that you have ensured that
references in the transmuted value do not outlive their referents. See
[`Assume::lifetimes`](assume-struct-and-fields.md) for examples.

## `SAFETY`

```rust
pub const SAFETY: Self
```

`impl Assume`. Nightly-only: `transmutability`.

With this, [`TransmuteFrom`](../transmute-from-trait.md) assumes only that you have ensured that
undefined behavior does not arise from using the transmuted value. See
[`Assume::safety`](assume-struct-and-fields.md) for examples.

## `VALIDITY`

```rust
pub const VALIDITY: Self
```

`impl Assume`. Nightly-only: `transmutability`.

With this, [`TransmuteFrom`](../transmute-from-trait.md) assumes only that you have ensured that the
value being transmuted is a bit-valid instance of the transmuted value.
See [`Assume::validity`](assume-struct-and-fields.md) for examples.

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L300).
