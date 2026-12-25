# `std::cmp::Ordering` enum

`std::cmp::Ordering`, also `core::cmp::Ordering`.

```rust
#[repr(i8)]
pub enum Ordering {
    Less = -1,
    Equal = 0,
    Greater = 1,
}
```

Stable since 1.0.0.

An `Ordering` is the result of a comparison between two values.

## Examples

```rust
use std::cmp::Ordering;

assert_eq!(1.cmp(&2), Ordering::Less);

assert_eq!(1.cmp(&1), Ordering::Equal);

assert_eq!(2.cmp(&1), Ordering::Greater);
```

## Variants

- **`Less`**: An ordering where a compared value is less than another.
- **`Equal`**: An ordering where a compared value is equal to another.
- **`Greater`**: An ordering where a compared value is greater than another.

## Trait implementations

```rust
impl Clone for Ordering
impl Eq for Ordering
impl PartialOrd for Ordering
impl Ord for Ordering
impl StructuralPartialEq for Ordering
impl PartialEq for Ordering
impl Copy for Ordering
impl Debug for Ordering
impl Hash for Ordering
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L420).
