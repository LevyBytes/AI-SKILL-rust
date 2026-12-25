# `clippy::only_used_in_recursion` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.61.0.

Message: arguments that is only used in recursion can be removed

## What it does

Checks for arguments that are only used in recursion with no side-effects.

## Why is this bad?

It could contain a useless calculation and can make function simpler.

The arguments can be involved in calculations and assignments but as long as
the calculations have no side-effects (function calls or mutating dereference)
and the assigned variables are also only in recursion, it is useless.

## Example

```rust,no_run
fn f(a: usize, b: usize) -> usize {
    if a == 0 {
        1
    } else {
        f(a - 1, b + 1)
    }
}
# fn main() {
#     print!("{}", f(1, 1));
# }
```

Use instead:

```rust,no_run
fn f(a: usize) -> usize {
    if a == 0 {
        1
    } else {
        f(a - 1)
    }
}
# fn main() {
#     print!("{}", f(1));
# }
```

## Known problems

Too many code paths in the linting code are currently untested and prone to produce false
positives or are prone to have performance implications.

In some cases, this would not catch all useless arguments.

```rust,no_run
fn foo(a: usize, b: usize) -> usize {
    let f = |x| x + 1;

    if a == 0 {
        1
    } else {
        foo(a - 1, f(b))
    }
}
```

For example, the argument `b` is only used in recursion, but the lint would not catch it.

List of some examples that can not be caught:

- binary operation of non-primitive types
- closure usage
- some `break` relative operations
- struct pattern binding

Also, when you recurse the function name with path segments, it is not possible to detect.

Source: [`only_used_in_recursion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/only_used_in_recursion.rs#L18).
