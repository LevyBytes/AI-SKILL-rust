# `clippy::large_enum_variant` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: large size difference between variants on an enum

## What it does

Checks for large size differences between variants on
`enum`s.

## Why is this bad?

Enum size is bounded by the largest variant. Having one
large variant can penalize the memory layout of that enum.

## Known problems

This lint obviously cannot take the distribution of
variants in your running program into account. It is possible that the
smaller variants make up less than 1% of all instances, in which case
the overhead is negligible and the boxing is counter-productive. Always
measure the change this lint suggests.

For types that implement `Copy`, the suggestion to `Box` a variant's
data would require removing the trait impl. The types can of course
still be `Clone`, but that is worse ergonomically. Depending on the
use case it may be possible to store the large data in an auxiliary
structure (e.g. Arena or ECS).

The lint will ignore the impact of generic types to the type layout by
assuming every type parameter is zero-sized. Depending on your use case,
this may lead to a false positive.

## Example

```rust,no_run
enum Test {
    A(i32),
    B([i32; 8000]),
}
```

Use instead:

```rust,no_run
// Possibly better
enum Test2 {
    A(i32),
    B(Box<[i32; 8000]>),
}
```

## Configuration

- [`enum-variant-size-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#enum-variant-size-threshold): The maximum size of an enum's variant to avoid box suggestion (default: `200`)

Source: [`large_enum_variant.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/large_enum_variant.rs#L12).
