# `std::net::hostname` function

```rust
pub fn hostname() -> Result<OsString>
```

`std::net::hostname`. Nightly-only: `gethostname`.

Returns the system hostname.

This can error out in platform-specific error cases;
for example, uefi and wasm, where hostnames aren't
supported.

## Underlying system calls

| Platform     | System call                                                                                             |
|--------------|---------------------------------------------------------------------------------------------------------|
| UNIX         | [`gethostname`](https://www.man7.org/linux/man-pages/man2/gethostname.2.html)                           |
| Windows (8+) | [`GetHostNameW`](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-gethostnamew) |

Note that platform-specific behavior [may change in the future](../io/platform-specific-behavior.md#platform-specific-behavior).

Source: [`hostname.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/hostname.rs#L20).
