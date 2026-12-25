# `Step`: `forward_overflowing` and `backward_overflowing`

## `forward_overflowing`

```rust
fn forward_overflowing(start: Self, count: usize) -> (Self, bool)
```

Required. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *successor*
of `self` `count` times along with a boolean tracking whether overflow
occurred.

If this would overflow the range of values supported by `Self`, the
value returned is unspecified and should not be relied on, though
typically wrapping (modular arithmetic) is the most effective
implementation to enable optimizations.

### Invariants

For any `a`, `n`, and `m`, where no overflow occurs:

* `Step::forward_overflowing(Step::forward_overflowing(a, n).0, m) == Step::forward_overflowing(a, n + m)`

For any `a` and `n`, where no overflow occurs:

* `Step::forward_overflowing(a, n) == (Step::forward_checked(a, n).unwrap(), false)`

For any `a` and `n`:

* `Step::forward_overflowing(a, n) == (0..n).fold((a, false), |(x, y), _| { let (s, o) = Step::forward_overflowing(x, 1); (s, y || o) })`
  * Corollary: `Step::forward_overflowing(a, 0) == (a, false)`

## `backward_overflowing`

```rust
fn backward_overflowing(start: Self, count: usize) -> (Self, bool)
```

Required. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *successor*
of `self` `count` times along with a boolean tracking whether overflow
occurred.

If this would overflow the range of values supported by `Self`, the
value returned is unspecified and should not be relied on, though
typically wrapping (modular arithmetic) is the most effective
implementation to enable optimizations.

### Invariants

For any `a`, `n`, and `m`, where no overflow occurs:

* `Step::backward_overflowing(Step::backward_overflowing(a, n).0, m) == Step::backward_overflowing(a, n + m)`

For any `a` and `n`, where no overflow occurs:

* `Step::backward_overflowing(a, n) == (Step::backward_checked(a, n).unwrap(), false)`

For any `a` and `n`:

* `Step::backward_overflowing(a, n) == (0..n).fold((a, false), |(x, y), _| { let (s, o) = Step::backward_overflowing(x, 1); (s, y || o) })`
  * Corollary: `Step::backward_overflowing(a, 0) == (a, false)`

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L92).
