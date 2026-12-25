# `black_box`: why a benchmark needs it

## When is this useful?

While not suitable in those mission-critical cases, `black_box`'s functionality can generally be
relied upon for benchmarking, and should be used there. It will try to ensure that the
compiler doesn't optimize away part of the intended test code based on context. For
example:

```rust
fn contains(haystack: &[&str], needle: &str) -> bool {
    haystack.iter().any(|x| x == &needle)
}

pub fn benchmark() {
    let haystack = vec!["abc", "def", "ghi", "jkl", "mno"];
    let needle = "ghi";
    for _ in 0..10 {
        contains(&haystack, needle);
    }
}
```

The compiler could theoretically make optimizations like the following:

- The `needle` and `haystack` do not change, move the call to `contains` outside the loop and
  delete the loop
- Inline `contains`
- `needle` and `haystack` have values known at compile time, `contains` is always true. Remove
  the call and replace with `true`
- Nothing is done with the result of `contains`: delete this function call entirely
- `benchmark` now has no purpose: delete this function

It is not likely that all of the above happens, but the compiler is definitely able to make some
optimizations that could result in a very inaccurate benchmark. This is where `black_box` comes
in:

```rust
use std::hint::black_box;

// Same `contains` function.
fn contains(haystack: &[&str], needle: &str) -> bool {
    haystack.iter().any(|x| x == &needle)
}

pub fn benchmark() {
    let haystack = vec!["abc", "def", "ghi", "jkl", "mno"];
    let needle = "ghi";
    for _ in 0..10 {
        // Force the compiler to run `contains`, even though it is a pure function whose
        // results are unused.
        black_box(contains(
            // Prevent the compiler from making assumptions about the input.
            black_box(&haystack),
            black_box(needle),
        ));
    }
}
```

This essentially tells the compiler to block optimizations across any calls to `black_box`. So,
it now:

- Treats both arguments to `contains` as unpredictable: the body of `contains` can no longer be
  optimized based on argument values
- Treats the call to `contains` and its result as volatile: the body of `benchmark` cannot
  optimize this away

This makes our benchmark much more realistic to how the function would actually be used, where
arguments are usually not known at compile time and the result is used in some way.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L490).
