# `clippy::same_functions_in_if_condition` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.41.0.

Message: consecutive `if`s with the same function call

## What it does

Checks for consecutive `if`s with the same function call.

## Why is this bad?

This is probably a copy & paste error.
Despite the fact that function can have side effects and `if` works as
intended, such an approach is implicit and can be considered a "code smell".

## Example

```rust,ignore
if foo() == bar {
    …
} else if foo() == bar {
    …
}
```

This probably should be:

```rust,ignore
if foo() == bar {
    …
} else if foo() == baz {
    …
}
```

or if the original code was not a typo and called function mutates a state,
consider move the mutation out of the `if` condition to avoid similarity to
a copy & paste error:

```rust,ignore
let first = foo();
if first == bar {
    …
} else {
    let second = foo();
    if second == bar {
    …
    }
}
```

Source: [`ifs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ifs/mod.rs#L119).
