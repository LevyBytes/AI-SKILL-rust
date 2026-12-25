# `std::thread::sleep` and `sleep_ms`

## `sleep`

```rust
pub fn sleep(dur: Duration)
```

`std::thread::sleep`. Stable since 1.4.0.

Puts the current thread to sleep for at least the specified amount of time.

The thread may sleep longer than the duration specified due to scheduling
specifics or platform-dependent functionality. It will never sleep less.

This function is blocking, and should not be used in `async` functions.

### Platform-specific behavior

On Unix platforms, the underlying syscall may be interrupted by a
spurious wakeup or signal handler. To ensure the sleep occurs for at least
the specified duration, this function may invoke that system call multiple
times.
Platforms which do not support nanosecond precision for sleeping will
have `dur` rounded up to the nearest granularity of time they can sleep for.

Currently, specifying a zero duration on Unix platforms returns immediately
without invoking the underlying [`nanosleep`](https://linux.die.net/man/2/nanosleep) syscall, whereas on Windows
platforms the underlying [`Sleep`](https://docs.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-sleep) syscall is always invoked.
If the intention is to yield the current time-slice you may want to use
[`yield_now`](yield-now-function.md) instead.

### Examples

```rust,no_run
use std::{thread, time};

let ten_millis = time::Duration::from_millis(10);
let now = time::Instant::now();

thread::sleep(ten_millis);

assert!(now.elapsed() >= ten_millis);
```

## `sleep_ms`

```rust
pub fn sleep_ms(ms: u32)
```

`std::thread::sleep_ms`. Stable since 1.0.0. Deprecated since 1.6.0: replaced by `std::thread::sleep`.

Uses [`sleep`](#sleep).

Puts the current thread to sleep for at least the specified amount of time.

The thread may sleep longer than the duration specified due to scheduling
specifics or platform-dependent functionality. It will never sleep less.

This function is blocking, and should not be used in `async` functions.

### Platform-specific behavior

On Unix platforms, the underlying syscall may be interrupted by a
spurious wakeup or signal handler. To ensure the sleep occurs for at least
the specified duration, this function may invoke that system call multiple
times.

### Examples

```rust,no_run
use std::thread;

// Let's sleep for 2 seconds:
thread::sleep_ms(2000);
```

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L292).
