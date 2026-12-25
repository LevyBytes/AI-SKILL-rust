# `PartialOrd`: `partial_cmp`

```rust
#[must_use]
fn partial_cmp(&self, other: &Rhs) -> Option<Ordering>
```

Required. Stable since 1.0.0; const is nightly-only: `const_cmp`.

This method returns an ordering between `self` and `other` values if one exists.

## Examples

```rust
use std::cmp::Ordering;

let result = 1.0.partial_cmp(&2.0);
assert_eq!(result, Some(Ordering::Less));

let result = 1.0.partial_cmp(&1.0);
assert_eq!(result, Some(Ordering::Equal));

let result = 2.0.partial_cmp(&1.0);
assert_eq!(result, Some(Ordering::Greater));
```

When comparison is impossible:

```rust
let result = f64::NAN.partial_cmp(&1.0);
assert_eq!(result, None);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1487).
