# `invalid_atomic_ordering` lint (deny by default)

The `invalid_atomic_ordering` lint detects passing an `Ordering`
to an atomic operation that does not support that ordering.

## Example

```rust,compile_fail
# use core::sync::atomic::{AtomicU8, Ordering};
let atom = AtomicU8::new(0);
let value = atom.load(Ordering::Release);
# let _ = value;
```

This will produce:

```text
error: atomic loads cannot have `Release` or `AcqRel` ordering
 --> lint_example.rs:4:23
  |
4 | let value = atom.load(Ordering::Release);
  |                       ^^^^^^^^^^^^^^^^^
  |
  = help: consider using ordering modes `Acquire`, `SeqCst` or `Relaxed`
  = note: `#[deny(invalid_atomic_ordering)]` on by default
```

## Explanation

Some atomic operations are only supported for a subset of the
`atomic::Ordering` variants. Passing an unsupported variant will cause
an unconditional panic at runtime, which is detected by this lint.

This lint will trigger in the following cases: (where `AtomicType` is an
atomic type from `core::sync::atomic`, such as `AtomicBool`,
`AtomicPtr`, `AtomicUsize`, or any of the other integer atomics).

- Passing `Ordering::Acquire` or `Ordering::AcqRel` to
  `AtomicType::store`.

- Passing `Ordering::Release` or `Ordering::AcqRel` to
  `AtomicType::load`.

- Passing `Ordering::Relaxed` to `core::sync::atomic::fence` or
  `core::sync::atomic::compiler_fence`.

- Passing `Ordering::Release` or `Ordering::AcqRel` as the failure
  ordering for any of `AtomicType::compare_exchange`,
  `AtomicType::compare_exchange_weak`, `AtomicType::update`, or
  `AtomicType::try_update`.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-atomic-ordering).
