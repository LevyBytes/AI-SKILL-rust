# `std::hint::black_box` function

```rust
pub const fn black_box<T>(dummy: T) -> T
```

`std::hint::black_box`, also `core::hint::black_box`. Stable since 1.66.0; const since 1.86.0.

An identity function that *__hints__* to the compiler to be maximally pessimistic about what
`black_box` could do.

Unlike [`std::convert::identity`](../convert/identity-function.md), a Rust compiler is encouraged to assume that `black_box` can
use `dummy` in any possible valid way that Rust code is allowed to without introducing undefined
behavior in the calling code. This property makes `black_box` useful for writing code in which
certain optimizations are not desired, such as benchmarks.

Note however, that `black_box` is only (and can only be) provided on a "best-effort" basis. The
extent to which it can block optimisations may vary depending upon the platform and code-gen
backend used. Programs cannot rely on `black_box` for *correctness*, beyond it behaving as the
identity function. As such, it **must not be relied upon to control critical program behavior.**
This also means that this function does not offer any guarantees for cryptographic or security
purposes.

This limitation is not specific to `black_box`; there is no mechanism in the entire Rust
language that can provide the guarantees required for constant-time cryptography.
(There is also no such mechanism in LLVM, so the same is true for every other LLVM-based compiler.)

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L490).
