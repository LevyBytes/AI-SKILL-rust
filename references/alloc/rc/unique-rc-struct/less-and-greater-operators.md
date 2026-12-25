# `UniqueRc`: the operators `<`, `<=`, `>` and `>=`

## `lt`

Less-than comparison for two `UniqueRc`s.

The two are compared by calling `<` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five < UniqueRc::new(6));
```

## `le`

'Less than or equal to' comparison for two `UniqueRc`s.

The two are compared by calling `<=` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five <= UniqueRc::new(5));
```

## `gt`

Greater-than comparison for two `UniqueRc`s.

The two are compared by calling `>` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five > UniqueRc::new(4));
```

## `ge`

'Greater than or equal to' comparison for two `UniqueRc`s.

The two are compared by calling `>=` on their inner values.

### Examples

```rust
#![feature(unique_rc_arc)]
use std::rc::UniqueRc;

let five = UniqueRc::new(5);

assert!(five >= UniqueRc::new(5));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4177).
