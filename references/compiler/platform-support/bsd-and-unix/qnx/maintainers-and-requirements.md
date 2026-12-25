# QNX: maintainers, supported versions and conditional compilation

## QNX

**Tier: 3**

Support for the [QNX®](https://qnx.com) [QNX Software Development Platform (SDP)](https://qnx.software/en/software/products-and-solutions/qnx-software-development-platform), version 7.0, 7.1 and 8.0.

The [QNX Software Development Platform (SDP)](https://qnx.software/en/software/products-and-solutions/qnx-software-development-platform) is a development environment that
you download and install on a host computer. It includes a C toolchain for your
host, an IDE, and various board support packages for different target platforms.
You can then use QNX SDP to build a custom run-time environment which you deploy
onto an embedded device. That run-time environment will include a microkernel,
whatever services you have selected, and perhaps one or more applications
written in Rust.

In QNX SDP 7.x the run-time environment is based on QNX Neutrino RTOS 7.x, while
in QNX SDP 8.0 the run-time environment is based on QNX OS 8.0. The name change
reflects architectural changes in the RTOS, but both use a microkernel design.

## Target maintainers

[@flba-eb](https://github.com/flba-eb)
[@gh-tr](https://github.com/gh-tr)
[@jonathanpallant](https://github.com/jonathanpallant)
[@japaric](https://github.com/japaric)

## Requirements

The following QNX SDP versions and compilation targets are supported:

| Target Tuple                        | QNX Version                   | Target Architecture | Full support | `no_std` support |
| ----------------------------------- | ----------------------------- | ------------------- | :----------: | :--------------: |
| `aarch64-unknown-qnx`               | QNX SDP 8.0+                  | AArch64             |      ?       |        ✓         |
| `x86_64-pc-qnx`                     | QNX SDP 8.0+                  | x86_64              |      ?       |        ✓         |
| `aarch64-unknown-nto-qnx710_iosock` | QNX SDP 7.1 with io-sock      | AArch64             |      ?       |        ✓         |
| `x86_64-pc-nto-qnx710_iosock`       | QNX SDP 7.1 with io-sock      | x86_64              |      ?       |        ✓         |
| `aarch64-unknown-nto-qnx710`        | QNX SDP 7.1 with io-pkt       | AArch64             |      ✓       |        ✓         |
| `x86_64-pc-nto-qnx710`              | QNX SDP 7.1 with io-pkt       | x86_64              |      ✓       |        ✓         |
| `aarch64-unknown-nto-qnx700`        | QNX SDP 7.0                   | AArch64             |      ?       |        ✓         |
| `i686-pc-nto-qnx700`                | QNX SDP 7.0                   | x86                 |      -       |        ✓         |

* QNX SDP 7.0 only offers the `io-pkt` network stack
* QNX SDP 7.1 uses the `io-pkt` network stack by default, but also includes the optional `io-sock` network stack
* QNX SDP 8.0 only offers the `io-sock` network stack

In the table above, 'full support' indicates support for building Rust
applications with the full standard library. A '?' means that support is
in-progress. `no_std` support is for building `#![no_std]` applications where
only `core` and `alloc` are available.

For building or using the Rust toolchain for QNX, the relevant version of the
[QNX Software Development Platform (SDP)](https://qnx.software/en/software/products-and-solutions/qnx-software-development-platform) must be installed and initialized.
Initialization is usually done by sourcing `qnxsdp-env.sh` (this will be
installed as part of the SDP, so see the installation instruction provided with
the SDP). Afterwards [`qcc`](https://www.qnx.com/developers/docs/latest/com.qnx.doc.neutrino.utilities/topic/q/qcc.html) (the QNX C/C++ compiler) should be available in
your system PATH because it will be called during Rust compilation (e.g. for
linking executables).

When linking `no_std` applications, they must link against `libc.so` (see
example). This is required because applications always link against the `crt`
library and `crt` depends on `libc.so`. This is done automatically when using
the standard library.

## Conditional compilation

For conditional compilation, the following QNX specific attributes are defined:

- `target_os` = `"nto"`
    - `target_env` = `"nto70"` (for QNX SDP 7.0)
    - `target_env` = `"nto71"` (for QNX SDP 7.1 with "classic" network stack "io_pkt")
    - `target_env` = `"nto71_iosock"` (for QNX SDP 7.1 with "new" network stack "io_sock")
- `target_os` = `"qnx"` (for QNX SDP 8.0 or higher)

Source: [`nto-qnx`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/nto-qnx.html).
