# `Step`: `forward` and `backward`

## `forward`

```rust
fn forward(start: Self, count: usize) -> Self
```

Provided. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *successor*
of `self` `count` times.

If this would overflow the range of values supported by `Self`,
this function is allowed to panic, wrap, or saturate.
The suggested behavior is to panic when debug assertions are enabled,
and to wrap or saturate otherwise.

Unsafe code should not rely on the correctness of behavior after overflow.

### Invariants

For any `a`, `n`, and `m`, where no overflow occurs:

* `Step::forward(Step::forward(a, n), m) == Step::forward(a, n + m)`

For any `a` and `n`, where no overflow occurs:

* `Step::forward_checked(a, n) == Some(Step::forward(a, n))`
* `Step::forward(a, n) == (0..n).fold(a, |x, _| Step::forward(x, 1))`
  * Corollary: `Step::forward(a, 0) == a`
* `Step::forward(a, n) >= a`
* `Step::backward(Step::forward(a, n), n) == a`

## `backward`

```rust
fn backward(start: Self, count: usize) -> Self
```

Provided. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *predecessor*
of `self` `count` times.

If this would overflow the range of values supported by `Self`,
this function is allowed to panic, wrap, or saturate.
The suggested behavior is to panic when debug assertions are enabled,
and to wrap or saturate otherwise.

Unsafe code should not rely on the correctness of behavior after overflow.

### Invariants

For any `a`, `n`, and `m`, where no overflow occurs:

* `Step::backward(Step::backward(a, n), m) == Step::backward(a, n + m)`

For any `a` and `n`, where no overflow occurs:

* `Step::backward_checked(a, n) == Some(Step::backward(a, n))`
* `Step::backward(a, n) == (0..n).fold(a, |x, _| Step::backward(x, 1))`
  * Corollary: `Step::backward(a, 0) == a`
* `Step::backward(a, n) <= a`
* `Step::forward(Step::backward(a, n), n) == a`

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L117).
