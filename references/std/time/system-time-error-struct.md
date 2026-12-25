# `std::time::SystemTimeError` struct

```rust
pub struct SystemTimeError(/* private fields */);
```

`std::time::SystemTimeError`. Stable since 1.8.0.

An error returned from the `duration_since` and `elapsed` methods on
`SystemTime`, used to learn how far in the opposite direction a system time
lies.

## Examples

```rust,no_run
use std::thread::sleep;
use std::time::{Duration, SystemTime};

let sys_time = SystemTime::now();
sleep(Duration::from_secs(1));
let new_sys_time = SystemTime::now();
match sys_time.duration_since(new_sys_time) {
    Ok(_) => {}
    Err(e) => println!("SystemTimeError difference: {:?}", e.duration()),
}
```

## `duration`

```rust
#[must_use]
pub fn duration(&self) -> Duration
```

`impl SystemTimeError`. Stable since 1.8.0.

Returns the positive duration which represents how far forward the
second system time was from the first.

A `SystemTimeError` is returned from the [`SystemTime::duration_since`](system-time-struct/duration-since-and-saturating-duration-since.md#duration_since)
and [`SystemTime::elapsed`](system-time-struct/now-and-elapsed.md#elapsed) methods whenever the second system time
represents a point later in time than the `self` of the method call.

### Examples

```rust,no_run
use std::thread::sleep;
use std::time::{Duration, SystemTime};

let sys_time = SystemTime::now();
sleep(Duration::from_secs(1));
let new_sys_time = SystemTime::now();
match sys_time.duration_since(new_sys_time) {
    Ok(_) => {}
    Err(e) => println!("SystemTimeError difference: {:?}", e.duration()),
}
```

## Trait implementations

```rust
impl Clone for SystemTimeError
impl Debug for SystemTimeError
impl Error for SystemTimeError
impl Display for SystemTimeError
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/time.rs#L270).
