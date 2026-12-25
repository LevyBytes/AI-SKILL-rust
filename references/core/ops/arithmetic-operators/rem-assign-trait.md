# `std::ops::RemAssign` trait

```rust
pub trait RemAssign<Rhs = Self>
```

`std::ops::RemAssign`, also `core::ops::RemAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The remainder assignment operator `%=`.

## Examples

```rust
use std::ops::RemAssign;

struct CookieJar { cookies: u32 }

impl RemAssign<u32> for CookieJar {
    fn rem_assign(&mut self, piles: u32) {
        self.cookies %= piles;
    }
}

let mut jar = CookieJar { cookies: 31 };
let piles = 4;

println!("Splitting up {} cookies into {} even piles!", jar.cookies, piles);

jar %= piles;

println!("{} cookies remain in the cookie jar!", jar.cookies);
```

## `rem_assign`

```rust
fn rem_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `%=` operation.

### Example

```rust
let mut x: u32 = 12;
x %= 10;
assert_eq!(x, 2);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L1028).
