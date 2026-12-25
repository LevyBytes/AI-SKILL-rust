# `Step`: `forward_checked` and `backward_checked`

## `forward_checked`

```rust
fn forward_checked(start: Self, count: usize) -> Option<Self>
```

Required. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *successor*
of `self` `count` times.

If this would overflow the range of values supported by `Self`, returns `None`.

### Invariants

For any `a`, `n`, and `m`:

* `Step::forward_checked(a, n).and_then(|x| Step::forward_checked(x, m)) == Step::forward_checked(a, m).and_then(|x| Step::forward_checked(x, n))`
* `Step::forward_checked(a, n).and_then(|x| Step::forward_checked(x, m)) == try { Step::forward_checked(a, n.checked_add(m)) }`

For any `a` and `n`:

* `Step::forward_checked(a, n) == (0..n).try_fold(a, |x, _| Step::forward_checked(&x, 1))`
  * Corollary: `Step::forward_checked(a, 0) == Some(a)`

## `backward_checked`

```rust
fn backward_checked(start: Self, count: usize) -> Option<Self>
```

Required. Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Returns the value that would be obtained by taking the *predecessor*
of `self` `count` times.

If this would overflow the range of values supported by `Self`, returns `None`.

### Invariants

For any `a`, `n`, and `m`:

* `Step::backward_checked(a, n).and_then(|x| Step::backward_checked(x, m)) == n.checked_add(m).and_then(|x| Step::backward_checked(a, x))`
* `Step::backward_checked(a, n).and_then(|x| Step::backward_checked(x, m)) == try { Step::backward_checked(a, n.checked_add(m)?) }`

For any `a` and `n`:

* `Step::backward_checked(a, n) == (0..n).try_fold(a, |x, _| Step::backward_checked(x, 1))`
  * Corollary: `Step::backward_checked(a, 0) == Some(a)`

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L67).
