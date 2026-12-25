# `BitXor`: `Output` and `bitxor`

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `^` operator.

## `bitxor`

```rust
#[must_use]
fn bitxor(self, rhs: Rhs) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the `^` operation.

### Examples

```rust
assert_eq!(true ^ false, true);
assert_eq!(true ^ true, false);
assert_eq!(5u8 ^ 1u8, 4);
assert_eq!(5u8 ^ 2u8, 7);
```

Source: [`bit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/bit.rs#L361).
