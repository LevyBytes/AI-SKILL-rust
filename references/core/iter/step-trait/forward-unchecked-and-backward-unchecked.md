# `Step`: `forward_unchecked` and `backward_unchecked`

## `forward_unchecked`

```rust
unsafe fn forward_unchecked(start: Self, count: usize) -> Self
```

Provided. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *successor*
of `self` `count` times.

### Safety

It is undefined behavior for this operation to overflow the
range of values supported by `Self`. If you cannot guarantee that this
will not overflow, use `forward` or `forward_checked` instead.

### Invariants

For any `a`:

* if there exists `b` such that `b > a`, it is safe to call `Step::forward_unchecked(a, 1)`
* if there exists `b`, `n` such that `steps_between(&a, &b) == Some(n)`,
  it is safe to call `Step::forward_unchecked(a, m)` for any `m <= n`.
  * Corollary: `Step::forward_unchecked(a, 0)` is always safe.

For any `a` and `n`, where no overflow occurs:

* `Step::forward_unchecked(a, n)` is equivalent to `Step::forward(a, n)`

## `backward_unchecked`

```rust
unsafe fn backward_unchecked(start: Self, count: usize) -> Self
```

Provided. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *predecessor*
of `self` `count` times.

### Safety

It is undefined behavior for this operation to overflow the
range of values supported by `Self`. If you cannot guarantee that this
will not overflow, use `backward` or `backward_checked` instead.

### Invariants

For any `a`:

* if there exists `b` such that `b < a`, it is safe to call `Step::backward_unchecked(a, 1)`
* if there exists `b`, `n` such that `steps_between(&b, &a) == (n, Some(n))`,
  it is safe to call `Step::backward_unchecked(a, m)` for any `m <= n`.
  * Corollary: `Step::backward_unchecked(a, 0)` is always safe.

For any `a` and `n`, where no overflow occurs:

* `Step::backward_unchecked(a, n)` is equivalent to `Step::backward(a, n)`

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L142).
