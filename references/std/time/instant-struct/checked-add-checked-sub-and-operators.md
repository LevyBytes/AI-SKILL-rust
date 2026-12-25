# `Instant`: `checked_add`, `checked_sub` and the `+` and `-` operators

## `checked_add`

```rust
pub fn checked_add(&self, duration: Duration) -> Option<Instant>
```

`impl Instant`. Stable since 1.34.0.

Returns `Some(t)` where `t` is the time `self + duration` if `t` can be represented as
`Instant` (which means it's inside the bounds of the underlying data structure), `None`
otherwise.

## `checked_sub`

```rust
pub fn checked_sub(&self, duration: Duration) -> Option<Instant>
```

`impl Instant`. Stable since 1.34.0.

Returns `Some(t)` where `t` is the time `self - duration` if `t` can be represented as
`Instant` (which means it's inside the bounds of the underlying data structure), `None`
otherwise.

## `Add<Duration>` for `Instant`

```rust
impl Add<Duration> for Instant {
    fn add(self, other: Duration) -> Instant;
}
```

Stable since 1.8.0.

### Panics

This function may panic if the resulting point in time cannot be represented by the
underlying data structure. See [`Instant::checked_add`](#checked_add) for a version without panic.

## `Sub` for `Instant`

```rust
impl Sub for Instant {
    fn sub(self, other: Instant) -> Duration;
}
```

Stable since 1.8.0.

Returns the amount of time elapsed from another instant to this one,
or zero duration if that instant is later than this one.

### Panics

Previous Rust versions panicked when `other` was later than `self`. Currently this
method saturates. Future versions may reintroduce the panic in some circumstances.
See [Monotonicity](os-specific-behaviors-and-system-calls.md#monotonicity).

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L396).
