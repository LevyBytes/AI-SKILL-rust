# Traits implemented by `Instant`

## Operator traits

```rust
impl Add<Duration> for Instant
impl AddAssign<Duration> for Instant
impl Sub<Duration> for Instant
impl SubAssign<Duration> for Instant
impl Sub for Instant
```

## Comparison, cloning, hashing and marker traits

```rust
impl Copy for Instant
impl Clone for Instant
impl StructuralPartialEq for Instant
impl PartialEq for Instant
impl Eq for Instant
impl PartialOrd for Instant
impl Ord for Instant
impl Hash for Instant
```

## Formatting and error traits

```rust
impl Debug for Instant
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L156).
