# Integer types: `strict_div_euclid`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `strict_div_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_div_euclid(self, rhs: Self) -> Self
```

`impl u64`. Stable since 1.91.0; const since 1.91.0.

Strict Euclidean division. Computes `self.div_euclid(rhs)`.

Strict division on unsigned types is just normal division. There's no
way overflow could ever happen. This function exists so that all
operations are accounted for in the strict operations. Since, for the
positive integers, all common definitions of division are equal, this
is exactly equal to `self.strict_div(rhs)`.

### Panics

This function will panic if `rhs` is zero.

### Examples

```rust
assert_eq!(100u64.strict_div_euclid(10), 10);
```

The following panics because of division by zero:

```rust,should_panic
let _ = (1u64).strict_div_euclid(0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
