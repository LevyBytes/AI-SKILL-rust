# `clippy::used_underscore_items` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.83.0.

Message: using a item which is prefixed with an underscore

## What it does

Checks for the use of item with a single leading
underscore.

## Why is this bad?

A single leading underscore is usually used to indicate
that a item will not be used. Using such a item breaks this
expectation.

## Example

```rust,no_run
fn _foo() {}

struct _FooStruct {}

fn main() {
    _foo();
    let _ = _FooStruct{};
}
```

Use instead:

```rust,no_run
fn foo() {}

struct FooStruct {}

fn main() {
    foo();
    let _ = FooStruct{};
}
```

Source: [`misc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc.rs#L59).
