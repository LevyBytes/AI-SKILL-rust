# `clippy::rc_clone_in_vec_init` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.63.0.

Message: initializing reference-counted pointer in `vec![elem; len]`

## What it does

Checks for reference-counted pointers (`Arc`, `Rc`, `rc::Weak`, and `sync::Weak`)
in `vec![elem; len]`

## Why is this bad?

This will create `elem` once and clone it `len` times - doing so with `Arc`/`Rc`/`Weak`
is a bit misleading, as it will create references to the same pointer, rather
than different instances.

## Example

```rust,no_run
let v = vec![std::sync::Arc::new("some data".to_string()); 100];
// or
let v = vec![std::rc::Rc::new("some data".to_string()); 100];
```

Use instead:

```rust,no_run
// Initialize each value separately:
let mut data = Vec::with_capacity(100);
for _ in 0..100 {
    data.push(std::rc::Rc::new("some data".to_string()));
}

// Or if you want clones of the same reference,
// Create the reference beforehand to clarify that
// it should be cloned for each value
let data = std::rc::Rc::new("some data".to_string());
let v = vec![data; 100];
```

Source: [`rc_clone_in_vec_init.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/rc_clone_in_vec_init.rs#L12).
