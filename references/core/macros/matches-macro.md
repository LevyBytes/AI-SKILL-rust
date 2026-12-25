# `matches!` macro

```rust
macro_rules! matches {
    ($expression:expr, $pattern:pat $(if $guard:expr)? $(,)?) => { ... };
}
```

`std::matches`, also `core::matches`. Stable since 1.42.0.

Returns whether the given expression matches the provided pattern.

The pattern syntax is exactly the same as found in a match arm. The optional if guard can be
used to add additional checks that must be true for the matched value, otherwise this macro will
return `false`.

When testing that a value matches a pattern, it's generally preferable to use
[`assert_matches!`](assert-matches-macro.md) as it will print the debug representation of the value if the assertion
fails.

## Examples

```rust
let foo = 'f';
assert!(matches!(foo, 'A'..='Z' | 'a'..='z'));

let bar = Some(4);
assert!(matches!(bar, Some(x) if x > 2));
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L431).
