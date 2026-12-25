# `UniqueArc`: the operators `<`, `<=`, `>` and `>=`

## `lt`

Less-than comparison for two `UniqueArc`s.

The two are compared by calling `<` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;

let five = UniqueArc::new(5);

assert!(five < UniqueArc::new(6));
```

## `le`

'Less than or equal to' comparison for two `UniqueArc`s.

The two are compared by calling `<=` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;

let five = UniqueArc::new(5);

assert!(five <= UniqueArc::new(5));
```

## `gt`

Greater-than comparison for two `UniqueArc`s.

The two are compared by calling `>` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;

let five = UniqueArc::new(5);

assert!(five > UniqueArc::new(4));
```

## `ge`

'Greater than or equal to' comparison for two `UniqueArc`s.

The two are compared by calling `>=` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::sync::UniqueArc;

let five = UniqueArc::new(5);

assert!(five >= UniqueArc::new(5));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4656).
