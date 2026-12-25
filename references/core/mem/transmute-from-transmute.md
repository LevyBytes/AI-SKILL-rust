# `TransmuteFrom`: `transmute`

```rust
unsafe fn transmute(src: Src) -> Self
where
    Src: Sized,
    Self: Sized,
```

Provided. Nightly-only: `transmutability`.

Transmutes a `Src` value into a `Self`.

## Safety

The safety obligations of the caller depend on the value of `ASSUME`:

- If [`ASSUME.alignment`](assume-struct/assume-struct-and-fields.md), the caller must guarantee
  that the addresses of references in the returned `Self` satisfy the
  alignment requirements of their referent types.
- If [`ASSUME.lifetimes`](assume-struct/assume-struct-and-fields.md), the caller must guarantee
  that references in the returned `Self` will not outlive their
  referents.
- If [`ASSUME.safety`](assume-struct/assume-struct-and-fields.md), the returned value might not
  satisfy the library safety invariants of `Self`, and the caller must
  guarantee that undefined behavior does not arise from uses of the
  returned value.
- If [`ASSUME.validity`](assume-struct/assume-struct-and-fields.md), the caller must guarantee
  that `src` is a bit-valid instance of `Self`.

When satisfying the above obligations (if any), the caller must *not*
assume that this trait provides any inherent guarantee of layout
[portability](transmute-from-trait.md#portability) or [stability](transmute-from-trait.md#stability).

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L116).
