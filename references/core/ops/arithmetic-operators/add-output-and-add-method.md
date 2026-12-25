# `Add`: `Output` and `add`

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `+` operator.

## `add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
fn add(self, rhs: Rhs) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the `+` operation.

### Example

```rust
assert_eq!(12 + 1, 13);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L79).
