# `std::iter::ByRefSized` struct

```rust
pub struct ByRefSized<'a, I>(pub &'a mut I);
```

`std::iter::ByRefSized`, also `core::iter::ByRefSized`. Nightly-only: `std_internals`.

Like `Iterator::by_ref`, but requiring `Sized` so it can forward generics.

Ideally this will no longer be required, eventually, but as can be seen in
the benchmarks (as of Feb 2022 at least) `by_ref` can have performance cost.

## Trait implementations

```rust
impl<'a, I: Debug> Debug for ByRefSized<'a, I>
impl<I: Iterator> Iterator for ByRefSized<'_, I>
impl<I: DoubleEndedIterator> DoubleEndedIterator for ByRefSized<'_, I>
```

Source: [`by_ref_sized.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/by_ref_sized.rs#L10).
