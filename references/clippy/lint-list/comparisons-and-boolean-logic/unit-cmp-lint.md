# `clippy::unit_cmp` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: comparing unit values

## What it does

Checks for comparisons to unit. This includes all binary
comparisons (like `==` and `<`) and asserts.

## Why is this bad?

Unit is always equal to itself, and thus is just a
clumsily written constant. Mostly this happens when someone accidentally
adds semicolons at the end of the operands.

## Example

```rust,no_run
# fn foo() {};
# fn bar() {};
# fn baz() {};
if {
    foo();
} == {
    bar();
} {
    baz();
}
```

is equal to

```rust,no_run
# fn foo() {};
# fn bar() {};
# fn baz() {};
{
    foo();
    bar();
    baz();
}
```

For asserts:

```rust,no_run
# fn foo() {};
# fn bar() {};
assert_eq!({ foo(); }, { bar(); });
```

will always succeed

Source: [`unit_types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unit_types/mod.rs#L51).
