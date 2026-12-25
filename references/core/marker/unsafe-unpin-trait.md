# `std::marker::UnsafeUnpin` trait

```rust
pub unsafe auto trait UnsafeUnpin
```

`std::marker::UnsafeUnpin`, also `core::marker::UnsafeUnpin`. Nightly-only: `unsafe_unpin`.

Used to determine whether a type contains any `UnsafePinned` (or `PhantomPinned`) internally,
but not through an indirection. This affects, for example, whether we emit `noalias` metadata
for `&mut T` or not.

This is part of [RFC 3467](https://rust-lang.github.io/rfcs/3467-unsafe-pinned.html), and is
tracked by [#125735](https://github.com/rust-lang/rust/issues/125735).

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L928).
