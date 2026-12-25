# Rust 1.8.0 (2016-04-14): Language and Performance

## Language

* Rust supports overloading of compound assignment statements like
  `+=` by implementing the [`AddAssign`](../../core/ops/arithmetic-operators/add-assign-trait.md), [`SubAssign`](../../core/ops/arithmetic-operators/sub-assign-trait.md),
  [`MulAssign`](../../core/ops/arithmetic-operators/mul-assign-trait.md), [`DivAssign`](../../core/ops/arithmetic-operators/div-assign-trait.md), [`RemAssign`](../../core/ops/arithmetic-operators/rem-assign-trait.md), [`BitAndAssign`](../../core/ops/bitwise-operators/bit-and-assign-trait.md),
  [`BitOrAssign`](../../core/ops/bitwise-operators/bit-orassign-trait.md), [`BitXorAssign`](../../core/ops/bitwise-operators/bit-xor-assign-trait.md), [`ShlAssign`](../../core/ops/bitwise-operators/shl-assign-trait.md), or [`ShrAssign`](../../core/ops/bitwise-operators/shr-assign-trait.md)
  traits. [RFC 953](https://github.com/rust-lang/rfcs/blob/master/text/0953-op-assign.md).
* Empty structs can be defined with braces, as in `struct Foo { }`, in
  addition to the non-braced form, `struct Foo;`. [RFC 218](https://github.com/rust-lang/rfcs/blob/master/text/0218-empty-struct-with-braces.md).

## Performance

* [Inlining hash functions lead to a 3% compile-time improvement in
  some workloads](https://github.com/rust-lang/rust/pull/31460).
* When using jemalloc, its symbols are [unprefixed so that it
  overrides the libc malloc implementation](https://github.com/rust-lang/rust/pull/31460). This means that for
  rustc, LLVM is now using jemalloc, which results in a 6%
  compile-time improvement on a specific workload.
* [Avoid quadratic growth in function size due to cleanups](https://github.com/rust-lang/rust/pull/31390).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
