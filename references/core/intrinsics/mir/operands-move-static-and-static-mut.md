# MIR operands: `Move`, `Static` and `StaticMut`

## `Move`

```rust
pub fn Move<T>(place: T) -> T
```

`std::intrinsics::mir::Move`, also `core::intrinsics::mir::Move`. Nightly-only: `custom_mir`.

## `Static`

```rust
pub fn Static<T>(s: T) -> &'static T
```

`std::intrinsics::mir::Static`, also `core::intrinsics::mir::Static`. Nightly-only: `custom_mir`.

## `StaticMut`

```rust
pub fn StaticMut<T>(s: T) -> *mut T
```

`std::intrinsics::mir::StaticMut`, also `core::intrinsics::mir::StaticMut`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L410).
