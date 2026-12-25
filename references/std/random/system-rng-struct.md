# `std::random::SystemRng` struct

`std::random::SystemRng`.

```rust
pub struct SystemRng;
```

Nightly-only: `random`.

The system random number generator.

This asks the system for random data suitable for cryptographic purposes
such as key generation. If security is a concern, consult the platform
documentation below for the specific guarantees your target provides.

The high quality of randomness provided by this source means it can be quite
slow on some targets. If you need a large quantity of random numbers and
security is not a concern, you might want to consider using an alternative
random number generator. That said, `std` attempts to use the fastest source
available on the system that still provides strong security. A custom random
number generator will in nearly all cases have weaker security attributes
than `SystemRng`.

## Blocking

The underlying syscalls might block the calling thread until there is
sufficient [entropy](<https:/en.wikipedia.org/wiki/Entropy_(information_theory)>) in the system to seed a procedural random number
generator. This is usually only a concern if the program runs immediately
after the system boots.

## Panicking

Calling `fill_bytes` will panic if the system cannot provide the required
random data. Due to the blocking behaviour described above, this is a
permanent condition in nearly all cases and implies that the system lacks
the facilities (hardware or software) necessary for collecting entropy.
Non-embedded systems usually do not suffer from this limitation.

## Underlying sources

Platform               | Source
-----------------------|---------------------------------------------------------------
Linux                  | [`getrandom`](https://www.man7.org/linux/man-pages/man2/getrandom.2.html) or [`/dev/urandom`](https://www.man7.org/linux/man-pages/man4/random.4.html) after polling `/dev/random`
Windows                | [`ProcessPrng`](https://learn.microsoft.com/en-us/windows/win32/seccng/processprng)
Apple                  | `CCRandomGenerateBytes`
DragonFly              | [`arc4random_buf`](https://man.dragonflybsd.org/?command=arc4random)
ESP-IDF                | [`esp_fill_random`](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/system/random.html#_CPPv415esp_fill_randomPv6size_t)
FreeBSD                | [`arc4random_buf`](https://man.freebsd.org/cgi/man.cgi?query=arc4random)
Fuchsia                | [`cprng_draw`](https://fuchsia.dev/reference/syscalls/cprng_draw)
Haiku                  | `arc4random_buf`
Illumos                | [`arc4random_buf`](https://www.illumos.org/man/3C/arc4random)
NetBSD                 | [`arc4random_buf`](https://man.netbsd.org/arc4random.3)
OpenBSD                | [`arc4random_buf`](https://man.openbsd.org/arc4random.3)
Solaris                | [`arc4random_buf`](https://docs.oracle.com/cd/E88353_01/html/E37843/arc4random-3c.html)
Vita                   | `arc4random_buf`
Hermit                 | `read_entropy`
Horizon, Cygwin        | `getrandom`
AIX, Hurd, QNX         | `/dev/urandom`
Redox                  | `/scheme/rand`
RTEMS                  | [`arc4random_buf`](https://docs.rtems.org/branches/main/bsp-howto/getentropy.html)
SGX                    | [`rdrand`](https://en.wikipedia.org/wiki/RDRAND)
SOLID                  | `SOLID_RNG_SampleRandomBytes`
TEEOS                  | `TEE_GenerateRandom`
UEFI                   | [`EFI_RNG_PROTOCOL`](https://uefi.org/specs/UEFI/2.10/37_Secure_Technologies.html#random-number-generator-protocol)
VxWorks                | `randABytes` after waiting for `randSecure` to become ready
WASIp1                 | [`random_get`](https://github.com/WebAssembly/WASI/blob/wasi-0.1/preview1/docs.md#-random_getbuf-pointeru8-buf_len-size---result-errno)
WASIp2                 | [`get-random-bytes`](https://github.com/WebAssembly/WASI/blob/main/proposals/random/imports.md#get-random-bytes-func)
WASIp3                 | [`get-random-bytes`](https://github.com/WebAssembly/WASI/blob/main/proposals/random/imports.md#get-random-bytes-func)
ZKVM                   | `sys_rand`

Note that the sources used might change over time.

Consult the documentation for the underlying operations on your supported
targets to determine whether they provide any particular desired properties,
such as support for reseeding on VM fork operations.

## Examples

Filling a buffer with random bytes

```rust
#![feature(random)]

use std::random::{Rng, SystemRng};

let mut buf = [0; 16];
SystemRng.fill_bytes(&mut buf);
dbg!(buf);
```

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/random.rs#L144).
