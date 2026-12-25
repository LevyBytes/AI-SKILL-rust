# `std::ops::DerefPure` marker trait

```rust
pub unsafe trait DerefPure: PointeeSized
```

`std::ops::DerefPure`, also `core::ops::DerefPure`. Nightly-only: `deref_pure_trait`.

Perma-unstable marker trait. Indicates that the type has a well-behaved [`Deref`](deref-trait-and-example.md#deref)
(and, if applicable, [`DerefMut`](deref-mut-trait.md)) implementation. This is relied on for soundness
of deref patterns.

FIXME(deref_patterns): The precise semantics are undecided; the rough idea is that
successive calls to `deref`/`deref_mut` without intermediate mutation should be
idempotent, in the sense that they return the same value as far as pattern-matching
is concerned. Calls to `deref`/`deref_mut` must leave the pointer itself likewise
unchanged.

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L297).
