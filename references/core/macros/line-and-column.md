# `line!` and `column!` macros

## `line!`

```rust
macro_rules! line {
    () => { ... };
}
```

`std::line`, also `core::line`. Stable since 1.0.0.

Expands to the line number on which it was invoked.

With [`column!`](#column) and [`file!`](file-macro.md), these macros provide debugging information for
developers about the location within the source.

The expanded expression has type `u32` and is 1-based, so the first line
in each file evaluates to 1, the second to 2, etc. This is consistent
with error messages by common compilers or popular editors.
The returned line is *not necessarily* the line of the `line!` invocation itself,
but rather the first macro invocation leading up to the invocation
of the `line!` macro.

### Examples

```rust
let current_line = line!();
println!("defined on line: {current_line}");
```

## `column!`

```rust
macro_rules! column {
    () => { ... };
}
```

`std::column`, also `core::column`. Stable since 1.0.0.

Expands to the column number at which it was invoked.

With [`line!`](#line) and [`file!`](file-macro.md), these macros provide debugging information for
developers about the location within the source.

The expanded expression has type `u32` and is 1-based, so the first column
in each line evaluates to 1, the second to 2, etc. This is consistent
with error messages by common compilers or popular editors.
The returned column is *not necessarily* the line of the `column!` invocation itself,
but rather the first macro invocation leading up to the invocation
of the `column!` macro.

### Examples

```rust
let current_col = column!();
println!("defined on column: {current_col}");
```

`column!` counts Unicode code points, not bytes or graphemes. As a result, the first two
invocations return the same value, but the third does not.

```rust
let a = ("foobar", column!()).1;
let b = ("人之初性本善", column!()).1;
let c = ("f̅o̅o̅b̅a̅r̅", column!()).1; // Uses combining overline (U+0305)

assert_eq!(a, b);
assert_ne!(b, c);
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1184).
