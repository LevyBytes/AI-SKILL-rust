# `Ord`: `cmp`

```rust
#[must_use]
fn cmp(&self, other: &Self) -> Ordering
```

Required. Stable since 1.0.0; const is nightly-only: `const_cmp`.

This method returns an [`Ordering`](../ordering-enum/ordering-enum.md) between `self` and `other`.

By convention, `self.cmp(&other)` returns the ordering matching the expression
`self <operator> other` if true.

## Examples

```rust
use std::cmp::Ordering;

assert_eq!(5.cmp(&10), Ordering::Less);
assert_eq!(10.cmp(&5), Ordering::Greater);
assert_eq!(5.cmp(&5), Ordering::Equal);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1063).
