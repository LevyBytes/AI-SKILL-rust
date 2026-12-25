# Traits implemented by `SystemTime`

## Operator traits

```rust
impl Add<Duration> for SystemTime
impl AddAssign<Duration> for SystemTime
impl Sub<Duration> for SystemTime
impl SubAssign<Duration> for SystemTime
```

## Comparison, cloning, hashing and marker traits

```rust
impl Copy for SystemTime
impl Clone for SystemTime
impl StructuralPartialEq for SystemTime
impl PartialEq for SystemTime
impl Eq for SystemTime
impl PartialOrd for SystemTime
impl Ord for SystemTime
impl Hash for SystemTime
```

## Formatting and error traits

```rust
impl Debug for SystemTime
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L248).
