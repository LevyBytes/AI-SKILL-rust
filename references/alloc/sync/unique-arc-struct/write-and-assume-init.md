# `UniqueArc`: finishing a `MaybeUninit` value with `write` and `assume_init`

## `write`

```rust
#[must_use]
pub fn write(this: Self, value: T) -> UniqueArc<T, A>
```

`impl<T, A: Allocator> UniqueArc<MaybeUninit<T>, A>`. Nightly-only: `unique_rc_arc`.

Writes the value and converts to `UniqueArc<T, A>`.

This method converts similarly to [`assume_init`](#assume_init) but
writes `value` into it before conversion, thus guaranteeing safety.

## `assume_init`

```rust
#[must_use]
pub unsafe fn assume_init(self) -> UniqueArc<T, A>
```

`impl<T, A: Allocator> UniqueArc<MaybeUninit<T>, A>`. Nightly-only: `unique_rc_arc`.

Converts to `UniqueArc<T, A>`.

### Safety

[Undefined behavior when the value is not yet initialized](../../rc/unique-rc-struct/write-and-assume-init.md#safety).

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L5090).
