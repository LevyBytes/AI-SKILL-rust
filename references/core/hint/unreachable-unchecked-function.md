# `std::hint::unreachable_unchecked` function

```rust
pub const unsafe fn unreachable_unchecked() -> !
```

`std::hint::unreachable_unchecked`, also `core::hint::unreachable_unchecked`. Stable since 1.27.0; const since 1.57.0.

Informs the compiler that the site which is calling this function is not
reachable, possibly enabling further optimizations.

## Safety

Reaching this function is *Undefined Behavior*.

As the compiler assumes that all forms of Undefined Behavior can never
happen, it will eliminate all branches in the surrounding code that it can
determine will invariably lead to a call to `unreachable_unchecked()`.

If the assumptions embedded in using this function turn out to be wrong -
that is, if the site which is calling `unreachable_unchecked()` is actually
reachable at runtime - the compiler may have generated nonsensical machine
instructions for this situation, including in seemingly unrelated code,
causing difficult-to-debug problems.

Use this function sparingly. Consider using the [`unreachable!`](../macros/unreachable-macro.md) macro,
which may prevent some optimizations but will safely panic in case it is
actually reached at runtime. Benchmark your code to find out if using
`unreachable_unchecked()` comes with a performance benefit.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L103).
