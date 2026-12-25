# `debug_assert_eq!` and `debug_assert_ne!` macros

## `debug_assert_eq!`

```rust
macro_rules! debug_assert_eq {
    ($($arg:tt)*) => { ... };
}
```

`std::debug_assert_eq`, also `core::debug_assert_eq`. Stable since 1.0.0.

Asserts that two expressions are equal to each other.

On panic, this macro will print the values of the expressions with their
debug representations.

Unlike [`assert_eq!`](assert-eq-and-assert-ne.md#assert_eq), `debug_assert_eq!` statements are only enabled in non
optimized builds by default. An optimized build will not execute
`debug_assert_eq!` statements unless `-C debug-assertions` is passed to the
compiler. This makes `debug_assert_eq!` useful for checks that are too
expensive to be present in a release build but may be helpful during
development. The result of expanding `debug_assert_eq!` is always type checked.

### Examples

```rust
let a = 3;
let b = 1 + 2;
debug_assert_eq!(a, b);
```

## `debug_assert_ne!`

```rust
macro_rules! debug_assert_ne {
    ($($arg:tt)*) => { ... };
}
```

`std::debug_assert_ne`, also `core::debug_assert_ne`. Stable since 1.13.0.

Asserts that two expressions are not equal to each other.

On panic, this macro will print the values of the expressions with their
debug representations.

Unlike [`assert_ne!`](assert-eq-and-assert-ne.md#assert_ne), `debug_assert_ne!` statements are only enabled in non
optimized builds by default. An optimized build will not execute
`debug_assert_ne!` statements unless `-C debug-assertions` is passed to the
compiler. This makes `debug_assert_ne!` useful for checks that are too
expensive to be present in a release build but may be helpful during
development. The result of expanding `debug_assert_ne!` is always type checked.

### Examples

```rust
let a = 3;
let b = 2;
debug_assert_ne!(a, b);
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L320).
