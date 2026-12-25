# Unstable library features: platform modules and runtime internals

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `alloctests` | no public item | none |
| `motor_ext` | no public item | [#147456](https://github.com/rust-lang/rust/issues/147456) |
| `profiler_runtime_lib` | no public item | none |
| `restricted_std` | no public item | none |
| `rt` | no public item | none |
| `sgx_platform` | no public item | [#56975](https://github.com/rust-lang/rust/issues/56975) |
| `solid_ext` | no public item | none |
| `uefi_std` | no public item | [#100499](https://github.com/rust-lang/rust/issues/100499) |
| `wasip2` | `os::wasip2` | none |
| `windows_c` | `sys::pal::windows::c::windows_sys::SOCKADDR`, `sys::pal::windows::c::windows_sys::OVERLAPPED`, `windows_sys` and 2 more | none |
| `windows_handle` | `sys::pal::windows::handle::Handle` | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
