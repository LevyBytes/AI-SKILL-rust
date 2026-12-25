# `std::thread::sleep_until`: declaration and underlying system calls

```rust
pub fn sleep_until(deadline: Instant)
```

`std::thread::sleep_until`. Nightly-only: `thread_sleep_until`.

Puts the current thread to sleep until the specified deadline has passed.

If the deadline has already passed at the time this function is called, it
will return immediately. Note that the thread may still be asleep after the
deadline specified due to scheduling specifics or platform-dependent
functionality. It will never wake before.

This function is blocking, and should not be used in `async` functions.

### Platform-specific behavior

In most cases this function will call an OS specific function. Where that
is not supported [`sleep`](sleep-and-sleep-ms.md#sleep) is used. Those platforms are referred to as other
in the table below.

## Underlying System calls

The following system calls are [currently](../io/platform-specific-behavior.md#platform-specific-behavior) being used:

|  Platform |               System call                                            |
|-----------|----------------------------------------------------------------------|
| Linux     | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| BSD except OpenBSD | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                       |
| Android   | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Solaris   | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Illumos   | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Dragonfly | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Hurd      | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Vxworks   | [`clock_nanosleep`](https://linux.die.net/man/3/clock_nanosleep) (Monotonic Clock)                                |
| Apple     | `mach_wait_until`                                                    |
| Fuchsia   | [`zx_nanosleep`](https://fuchsia.dev/reference/syscalls/nanosleep)                                                     |
| Other     | `sleep_until` uses [`sleep`](sleep-and-sleep-ms.md#sleep) and does not issue a syscall itself     |

**Disclaimer:** These system calls might change over time.

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L394).
