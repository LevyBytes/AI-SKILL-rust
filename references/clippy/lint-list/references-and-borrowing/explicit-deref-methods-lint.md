# `clippy::explicit_deref_methods` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.44.0.

Message: Explicit use of deref or deref_mut method while not in a method chain.

## What it does

Checks for explicit `deref()` or `deref_mut()` method calls.

Doesn't lint inside the implementation of the `Deref` or `DerefMut` traits.

## Why is this bad?

Dereferencing by `&*x` or `&mut *x` is clearer and more concise,
when not part of a method chain.

## Example

```rust,no_run
use std::ops::Deref;
let a: &mut String = &mut String::from("foo");
let b: &str = a.deref();
```

Use instead:

```rust,no_run
let a: &mut String = &mut String::from("foo");
let b = &*a;
```

This lint excludes all of:

```rust,ignore
let _ = d.unwrap().deref();
let _ = Foo::deref(&foo);
let _ = <Foo as Deref>::deref(&foo);
```

Source: [`dereference.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/dereference.rs#L49).
