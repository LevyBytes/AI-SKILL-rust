# `SystemTime`: `checked_add`, `checked_sub`, `saturating_add`, `saturating_sub` and the `+` operator

## `checked_add`

```rust
pub fn checked_add(&self, duration: Duration) -> Option<SystemTime>
```

`impl SystemTime`. Stable since 1.34.0.

Returns `Some(t)` where `t` is the time `self + duration` if `t` can be represented as
`SystemTime` (which means it's inside the bounds of the underlying data structure), `None`
otherwise.

In the case that the `duration` is smaller than the time precision of the operating
system, `Some(self)` will be returned.

## `checked_sub`

```rust
pub fn checked_sub(&self, duration: Duration) -> Option<SystemTime>
```

`impl SystemTime`. Stable since 1.34.0.

Returns `Some(t)` where `t` is the time `self - duration` if `t` can be represented as
`SystemTime` (which means it's inside the bounds of the underlying data structure), `None`
otherwise.

In the case that the `duration` is smaller than the time precision of the operating
system, `Some(self)` will be returned.

## `saturating_add`

```rust
pub fn saturating_add(&self, duration: Duration) -> SystemTime
```

`impl SystemTime`. Nightly-only: `time_saturating_systemtime`.

Saturating [`SystemTime`](system-time-struct.md) addition, computing `self + duration`,
returning [`SystemTime::MAX`](max-and-min.md#max) if overflow occurred.

In the case that the `duration` is smaller than the time precision of
the operating system, `self` will be returned.

## `saturating_sub`

```rust
pub fn saturating_sub(&self, duration: Duration) -> SystemTime
```

`impl SystemTime`. Nightly-only: `time_saturating_systemtime`.

Saturating [`SystemTime`](system-time-struct.md) subtraction, computing `self - duration`,
returning [`SystemTime::MIN`](max-and-min.md#min) if overflow occurred.

In the case that the `duration` is smaller than the time precision of
the operating system, `self` will be returned.

## `Add<Duration>` for `SystemTime`

```rust
impl Add<Duration> for SystemTime {
    fn add(self, dur: Duration) -> SystemTime;
}
```

Stable since 1.8.0.

### Panics

This function may panic if the resulting point in time cannot be represented by the
underlying data structure. See [`SystemTime::checked_add`](#checked_add) for a version without panic.

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L671).
