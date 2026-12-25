# `clippy::rc_buffer` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.48.0.

Message: shared ownership of a buffer type

## What it does

Checks for `Rc<T>` and `Arc<T>` when `T` is a mutable buffer type such as `String` or `Vec`.

## Why restrict this?

Expressions such as `Rc<String>` usually have no advantage over `Rc<str>`, since
it is larger and involves an extra level of indirection, and doesn't implement `Borrow<str>`.

While mutating a buffer type would still be possible with `Rc::get_mut()`, it only
works if there are no additional references yet, which usually defeats the purpose of
enclosing it in a shared ownership type. Instead, additionally wrapping the inner
type with an interior mutable container (such as `RefCell` or `Mutex`) would normally
be used.

## Known problems

This pattern can be desirable to avoid the overhead of a `RefCell` or `Mutex` for
cases where mutation only happens before there are any additional references.

## Example

```rust,ignore
# use std::rc::Rc;
fn foo(interned: Rc<String>) { ... }
```

Better:

```rust,ignore
fn foo(interned: Rc<str>) { ... }
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L198).
