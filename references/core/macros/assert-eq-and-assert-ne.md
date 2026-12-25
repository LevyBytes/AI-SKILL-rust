# `assert_eq!` and `assert_ne!` macros

## `assert_eq!`

```rust
macro_rules! assert_eq {
    ($left:expr, $right:expr $(,)?) => { ... };
    ($left:expr, $right:expr, $($arg:tt)+) => { ... };
}
```

`std::assert_eq`, also `core::assert_eq`. Stable since 1.0.0.

Asserts that two expressions are equal to each other (using [`PartialEq`](../cmp/partial-eq-trait/partial-eq-trait.md)).

Assertions are always checked in both debug and release builds, and cannot
be disabled. See [`debug_assert_eq!`](debug-assert-eq-and-debug-assert-ne.md#debug_assert_eq) for assertions that are disabled in
release builds by default.

On panic, this macro will print the values of the expressions with their
debug representations.

Like [`assert!`](assert-macro.md), this macro has a second form, where a custom
panic message can be provided.

### Examples

```rust
let a = 3;
let b = 1 + 2;
assert_eq!(a, b);

assert_eq!(a, b, "we are testing addition with {} and {}", a, b);
```

## `assert_ne!`

```rust
macro_rules! assert_ne {
    ($left:expr, $right:expr $(,)?) => { ... };
    ($left:expr, $right:expr, $($arg:tt)+) => { ... };
}
```

`std::assert_ne`, also `core::assert_ne`. Stable since 1.13.0.

Asserts that two expressions are not equal to each other (using [`PartialEq`](../cmp/partial-eq-trait/partial-eq-trait.md)).

Assertions are always checked in both debug and release builds, and cannot
be disabled. See [`debug_assert_ne!`](debug-assert-eq-and-debug-assert-ne.md#debug_assert_ne) for assertions that are disabled in
release builds by default.

On panic, this macro will print the values of the expressions with their
debug representations.

Like [`assert!`](assert-macro.md), this macro has a second form, where a custom
panic message can be provided.

### Examples

```rust
let a = 3;
let b = 2;
assert_ne!(a, b);

assert_ne!(a, b, "we are testing that the values are not equal");
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L43).
