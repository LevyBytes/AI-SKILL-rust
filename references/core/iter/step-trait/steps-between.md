# `Step`: `steps_between`

```rust
fn steps_between(start: &Self, end: &Self) -> (usize, Option<usize>)
```

Required. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the bounds on the number of *successor* steps required to get from `start` to `end`
like [`Iterator::size_hint()`](../iterator-trait/advancing/size-hint.md).

Returns `(usize::MAX, None)` if the number of steps would overflow `usize`, or is infinite.

## Invariants

For any `a`, `b`, and `n`:

* `steps_between(&a, &b) == (n, Some(n))` if and only if `Step::forward_checked(&a, n) == Some(b)`
* `steps_between(&a, &b) == (n, Some(n))` if and only if `Step::backward_checked(&b, n) == Some(a)`
* `steps_between(&a, &b) == (n, Some(n))` only if `a <= b`
  * Corollary: `steps_between(&a, &b) == (0, Some(0))` if and only if `a == b`
* `steps_between(&a, &b) == (0, None)` if `a > b`

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L49).
