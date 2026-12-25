# `Reborrow` and `CoerceShared` traits and derive macros

## `Reborrow` trait

```rust
pub trait Reborrow
```

`std::marker::Reborrow`, also `core::marker::Reborrow`. Nightly-only: `reborrow`.

Allows value to be reborrowed as exclusive, creating a copy of the value
that disables the source for reads and writes for the lifetime of the copy.

## `Reborrow` derive macro

```rust
#[derive(Reborrow)]
```

`core::marker::Reborrow`. Nightly-only: `reborrow`.

Derive macro generating an impl of the trait `Reborrow`.

## `CoerceShared` trait

```rust
pub trait CoerceShared<Target: Copy>: Reborrow
```

`std::marker::CoerceShared`, also `core::marker::CoerceShared`. Nightly-only: `reborrow`.

Allows reborrowable value to be reborrowed as shared, creating a copy
that disables the source for writes for the lifetime of the copy.

## `CoerceShared` derive macro

```rust
#[derive(CoerceShared)]
```

`core::marker::CoerceShared`. Nightly-only: `reborrow`.

Derive macro generating an impl of the trait `CoerceShared`.

The shared target type must be specified with `#[coerce_shared(Target)]`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1353).
