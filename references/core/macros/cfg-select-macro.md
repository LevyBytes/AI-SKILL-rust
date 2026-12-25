# `cfg_select!` macro

```rust
pub macro cfg_select($($tt:tt)*) {
    ...
}
```

`std::cfg_select`, also `core::cfg_select`. Stable since 1.95.0.

Selects code at compile-time based on `cfg` predicates.

This macro evaluates, at compile-time, a series of `cfg` predicates,
selects the first that is true, and emits the code guarded by that
predicate. The code guarded by other predicates is not emitted.

An optional trailing `_` wildcard can be used to specify a fallback. If
none of the predicates are true, a [`compile_error`](compile-error-macro.md) is emitted.

## Example

```rust
cfg_select! {
    unix => {
        fn foo() { /* unix specific functionality */ }
    }
    target_pointer_width = "32" => {
        fn foo() { /* non-unix, 32-bit functionality */ }
    }
    _ => {
        fn foo() { /* fallback implementation */ }
    }
}
```

The `cfg_select!` macro can also be used in expression position, with or without braces on the
right-hand side:

```rust
let _some_string = cfg_select! {
    unix => "With great power comes great electricity bills",
    _ => { "Behind every successful diet is an unwatched pizza" }
};
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L237).
