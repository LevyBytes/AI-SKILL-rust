# `UniqueRc`: finishing a `MaybeUninit` value with `write` and `assume_init`

## `write`

```rust
#[must_use]
pub fn write(this: Self, value: T) -> UniqueRc<T, A>
```

`impl<T, A: Allocator> UniqueRc<MaybeUninit<T>, A>`. Nightly-only: `unique_rc_arc`.

Writes the value and converts to `UniqueRc<T, A>`.

This method converts similarly to [`assume_init`](#assume_init) but
writes `value` into it before conversion, thus guaranteeing safety.

## `assume_init`

```rust
#[must_use]
pub unsafe fn assume_init(self) -> UniqueRc<T, A>
```

`impl<T, A: Allocator> UniqueRc<MaybeUninit<T>, A>`. Nightly-only: `unique_rc_arc`.

Converts to `UniqueRc<T, A>`.

### Safety

As with [`MaybeUninit::assume_init`](../../../core/mem/maybe-uninit-union/assume-init.md),
it is up to the caller to guarantee that the value
really is in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4598).
