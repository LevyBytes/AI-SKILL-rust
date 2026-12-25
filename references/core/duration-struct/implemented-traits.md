# Traits implemented by `Duration`

## Operator traits

```rust
impl Add for Duration
impl AddAssign for Duration
impl Sub for Duration
impl SubAssign for Duration
impl Mul<u32> for Duration
impl Mul<Duration> for u32
impl MulAssign<u32> for Duration
impl Div<u32> for Duration
impl DivAssign<u32> for Duration
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for Duration
impl Copy for Duration
impl StructuralPartialEq for Duration
impl PartialEq for Duration
impl Eq for Duration
impl PartialOrd for Duration
impl Ord for Duration
impl Hash for Duration
impl Default for Duration
```

## Formatting and error traits

```rust
impl Debug for Duration
```

## Iterator traits

```rust
impl Sum for Duration
impl<'a> Sum<&'a Duration> for Duration
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L81).
