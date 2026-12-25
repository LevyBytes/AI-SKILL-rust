# Iteration options: `enforce-iter-loop-reborrow` and `max-suggested-slice-pattern-length`

## `enforce-iter-loop-reborrow`

Whether to recommend using implicit into iter for reborrowed values.

### Example

```no_run
let mut vec = vec![1, 2, 3];
let rmvec = &mut vec;
for _ in rmvec.iter() {}
for _ in rmvec.iter_mut() {}
```

Use instead:

```no_run
let mut vec = vec![1, 2, 3];
let rmvec = &mut vec;
for _ in &*rmvec {}
for _ in &mut *rmvec {}
```

**Default Value:** `false`

**Affected lints:**

* [`explicit_iter_loop`](../../../lint-list/loops/explicit-iter-loop-lint.md)

## `max-suggested-slice-pattern-length`

When Clippy suggests using a slice pattern, this is the maximum number of elements allowed in
the slice pattern that is suggested. If more elements are necessary, the lint is suppressed.
For example, `[_, _, _, e, ..]` is a slice pattern with 4 elements.

**Default Value:** `3`

**Affected lints:**

* [`index_refutable_slice`](../../../lint-list/match-and-patterns/index-refutable-slice-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#enforce-iter-loop-reborrow).
