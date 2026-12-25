# `uninhabited_static` lint (deny by default)

The `uninhabited_static` lint detects uninhabited statics.

## Example

```rust,compile_fail
enum Void {}
unsafe extern {
    static EXTERN: Void;
}
```

This will produce:

```text
error: static of uninhabited type
 --> lint_example.rs:4:5
  |
4 |     static EXTERN: Void;
  |     ^^^^^^^^^^^^^^^^^^^
  |
  = note: uninhabited statics cannot be initialized, and any access would be an immediate error
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #74840 <https://github.com/rust-lang/rust/issues/74840>
  = note: `#[deny(uninhabited_static)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

Statics with an uninhabited type can never be initialized, so they are impossible to define.
However, this can be side-stepped with an `extern static`, leading to problems later in the
compiler which assumes that there are no initialized uninhabited places (such as locals or
statics). This was accidentally allowed, but is being phased out.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#uninhabited-static).
