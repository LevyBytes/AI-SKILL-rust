# `BitAndAssign`: the `bitand_assign` method

```rust
fn bitand_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `&=` operation.

## Examples

```rust
let mut x = true;
x &= false;
assert_eq!(x, false);

let mut x = true;
x &= true;
assert_eq!(x, true);

let mut x: u8 = 5;
x &= 1;
assert_eq!(x, 1);

let mut x: u8 = 5;
x &= 2;
assert_eq!(x, 0);
```

Source: [`bit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/bit.rs#L739).
