# `PathBuf`: `capacity`, `reserve`, `try_reserve`, their exact forms, `shrink_to_fit` and `shrink_to`

## `capacity`

```rust
#[must_use]
pub fn capacity(&self) -> usize
```

`impl PathBuf`. Stable since 1.44.0.

Invokes [`capacity`](../../ffi/os-str/os-string-struct/capacity.md) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl PathBuf`. Stable since 1.44.0.

Invokes [`reserve`](../../ffi/os-str/os-string-struct/reserve-and-reserve-exact.md#reserve) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl PathBuf`. Stable since 1.63.0.

Invokes [`try_reserve`](../../ffi/os-str/os-string-struct/try-reserve-and-try-reserve-exact.md#try_reserve) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl PathBuf`. Stable since 1.44.0.

Invokes [`reserve_exact`](../../ffi/os-str/os-string-struct/reserve-and-reserve-exact.md#reserve_exact) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl PathBuf`. Stable since 1.63.0.

Invokes [`try_reserve_exact`](../../ffi/os-str/os-string-struct/try-reserve-and-try-reserve-exact.md#try_reserve_exact) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `shrink_to_fit`

```rust
pub fn shrink_to_fit(&mut self)
```

`impl PathBuf`. Stable since 1.44.0.

Invokes [`shrink_to_fit`](../../ffi/os-str/os-string-struct/shrink-to-fit-and-shrink-to.md#shrink_to_fit) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

## `shrink_to`

```rust
pub fn shrink_to(&mut self, min_capacity: usize)
```

`impl PathBuf`. Stable since 1.56.0.

Invokes [`shrink_to`](../../ffi/os-str/os-string-struct/shrink-to-fit-and-shrink-to.md#shrink_to) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1833).
