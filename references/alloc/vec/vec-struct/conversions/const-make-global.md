# `Vec`: `const_make_global`

```rust
pub const fn const_make_global(self) -> &'static [T]
where
    T: Freeze,
```

`impl<T> Vec<T>`. Nightly-only: `const_heap`; const is nightly-only: `const_heap`.

Interns the `Vec<T>`, making the underlying memory read-only. This method should be
called during compile time. (This is a no-op if called during runtime)

This method must be called if the memory used by `Vec` needs to appear in the final
values of constants.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L854).
