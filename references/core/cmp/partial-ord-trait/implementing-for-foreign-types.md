# `PartialOrd`: implementations that involve another crate's type

## Cross-crate considerations

Upholding the requirements stated above can become tricky when one crate implements `PartialOrd`
for a type of another crate (i.e., to allow comparing one of its own types with a type from the
standard library). The recommendation is to never implement this trait for a foreign type. In
other words, such a crate should do `impl PartialOrd<ForeignType> for LocalType`, but it should
*not* do `impl PartialOrd<LocalType> for ForeignType`.

This avoids the problem of transitive chains that criss-cross crate boundaries: for all local
types `T`, you may assume that no other crate will add `impl`s that allow comparing `T < U`. In
other words, if other crates add `impl`s that allow building longer transitive chains `U1 < ... < T < V1 < ...`, then all the types that appear to the right of `T` must be types that the crate
defining `T` already knows about. This rules out transitive chains where downstream crates can
add new `impl`s that "stitch together" comparisons of foreign types in ways that violate
transitivity.

Not having such foreign `impl`s also avoids forward compatibility issues where one crate adding
more `PartialOrd` implementations can cause build failures in downstream crates.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1458).
