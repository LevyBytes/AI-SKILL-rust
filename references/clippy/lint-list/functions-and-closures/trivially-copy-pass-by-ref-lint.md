# `clippy::trivially_copy_pass_by_ref` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: functions taking small copyable arguments by reference

## What it does

Checks for functions taking arguments by reference, where
the argument type is `Copy` and small enough to be more efficient to always
pass by value.

## Why is this bad?

In many calling conventions instances of structs will
be passed through registers if they fit into two or less general purpose
registers.

## Known problems

This lint is target dependent, some cases will lint on 64-bit targets but
not 32-bit or lower targets.

The configuration option `trivial_copy_size_limit` can be set to override
this limit for a project.

This lint attempts to allow passing arguments by reference if a reference
to that argument is returned. This is implemented by comparing the lifetime
of the argument and return value for equality. However, this can cause
false positives in cases involving multiple lifetimes that are bounded by
each other.

Also, it does not take account of other similar cases where getting memory addresses
matters; namely, returning the pointer to the argument in question,
and passing the argument, as both references and pointers,
to a function that needs the memory address. For further details, refer to
[this issue](https://github.com/rust-lang/rust-clippy/issues/5953)
that explains a real case in which this false positive
led to an **undefined behavior** introduced with unsafe code.

## Example

```rust,no_run
fn foo(v: &u32) {}
```

Use instead:

```rust,no_run
fn foo(v: u32) {}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`trivial-copy-size-limit`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#trivial-copy-size-limit): The maximum size (in bytes) to consider a `Copy` type for passing by value instead of by reference. (default: `target_pointer_width`)

Source: [`pass_by_ref_or_value.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pass_by_ref_or_value.rs#L56).
