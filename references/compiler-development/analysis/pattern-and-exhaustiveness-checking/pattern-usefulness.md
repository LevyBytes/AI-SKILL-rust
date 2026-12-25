# Pattern usefulness and the `rustc_pattern_analysis` crate

## Pattern and exhaustiveness checking

In Rust, pattern matching and bindings have a few very helpful properties.
The compiler will check that bindings are irrefutable when made and that match arms
are exhaustive.

## Pattern usefulness

The central question that usefulness checking answers is:
"in this match expression, is that branch redundant?".
More precisely, it boils down to computing whether,
given a list of patterns we have already seen,
a given new pattern might match any new value.

For example, in the following match expression,
we ask in turn whether each pattern might match something
that wasn't matched by the patterns above it.
Here we see the 4th pattern is redundant with the 1st;
that branch will get an "unreachable" warning.
The 3rd pattern may or may not be useful,
depending on whether `Foo` has other variants than `Bar`.
Finally, we can ask whether the whole match is exhaustive
by asking whether the wildcard pattern (`_`)
is useful relative to the list of all the patterns in that match.
Here we can see that `_` is useful (it would catch `(false, None)`);
this expression would therefore get a "non-exhaustive match" error.

```rust
// x: (bool, Option<Foo>)
match x {
    (true, _) => {} // 1
    (false, Some(Foo::Bar)) => {} // 2
    (false, Some(_)) => {} // 3
    (true, None) => {} // 4
}
```

Thus usefulness is used for two purposes: detecting unreachable code (which is useful to the user),
and ensuring that matches are exhaustive (which is important for soundness,
because a match expression can return a value).

## The algorithm

Exhaustiveness checking is run before MIR building in [`check_match`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_build/thir/pattern/check_match/index.html).
It is implemented in the [`rustc_pattern_analysis`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_pattern_analysis/index.html) crate,
with the core of the algorithm in the [`usefulness`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_pattern_analysis/usefulness/index.html) module.
That file contains a detailed description of the algorithm.

Source: [`pat-exhaustive-checking`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/pat-exhaustive-checking.md).
