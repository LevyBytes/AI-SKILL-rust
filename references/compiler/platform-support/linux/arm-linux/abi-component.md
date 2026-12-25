# ABI Component of an Arm Linux target name

* `gnueabi`
* `gnueabihf`
* `musleabi`
* `musleabihf`
* `ohos`
* `uclibceabi`
* `uclibceabihf`

You will need to select the appropriate ABI to match the system you want to be
running this code on. For example, running `eabihf` code on an `eabi` system
will not work correctly.

The `gnueabi` ABI component indicates support for using the GNU C Library
(glibc), and the Arm Embedded ABI (EABI). The EABI is a replacement for the
original ABI (now called the Old ABI or OABI), and it is the standard ABI for
32-bit Arm systems. With this ABI, function parameters that are `f32` or `f64`
are passed as if they were integers, instead of being passed in FPU
registers. Generally, these targets also disable the use of the FPU entirely,
although that isn't always true.

The `gnueabihf` ABI component is like `gnueabi`, except that it supports the
'hard-float' of the EABI. That is, function parameters that are `f32` or `f64`
are passed in FPU registers. Naturally, this makes the FPU mandatory.

Most 'desktop' Linux distributions (Debian, Ubuntu, Fedora, etc) use the GNU C
Library and so you should probably select either `gnueabi` or `gnueabihf`,
depending on whether your distribution is using 'soft-float' (EABI) or
'hard-float' (EABIHF). Debian happens to offer
[both](https://wiki.debian.org/ArmEabiPort)
[kinds](https://wiki.debian.org/ArmHardFloatPort).

The `musleabi` and `musleabihf` ABI components offer support for the [musl C
library](https://musl.libc.org/). This C library can be used to create 'static
binaries' that have no run-time library requirements (a feature that glibc
does not support). There are soft-float (`eabi`) and hard-float (`eabihf`)
variants, as per the `gnu*` targets above.

The `uclibceabi` and `uclibceabihf` ABI components are for the [uClibc-ng C
library](https://uclibc-ng.org/). This is sometimes used in light-weight
embedded Linux distributions, like those created with
[buildroot](https://www.buildroot.org/).

Source: [`arm-linux`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm-linux.html#abi-component).
