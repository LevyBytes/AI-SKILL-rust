# `conflicting_repr_hints` lint (deny by default)

The `conflicting_repr_hints` lint detects [`repr` attributes](../../../language/type-system/type-layout/representations.md) with
conflicting hints.

## Example

```rust,compile_fail
#[repr(u32, u64)]
enum Foo {
    Variant1,
}
```

This will produce:

```text
error[E0566]: conflicting representation hints
 --> lint_example.rs:2:8
  |
2 | #[repr(u32, u64)]
  |        ^^^  ^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #68585 <https://github.com/rust-lang/rust/issues/68585>
  = note: `#[deny(conflicting_repr_hints)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

The compiler incorrectly accepted these conflicting representations in
the past. This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future. See [issue #68585](https://github.com/rust-lang/rust/issues/68585) for more details.

To correct the issue, remove one of the conflicting hints.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#conflicting-repr-hints).
