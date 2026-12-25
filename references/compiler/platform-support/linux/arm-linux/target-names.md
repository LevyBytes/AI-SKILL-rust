# Arm Linux support in Rust: the targets and their names

The Arm Architecture has been around since the mid-1980s, going through nine
major revisions, many minor revisions, and spanning both 32-bit and 64-bit
architectures. This page covers 32-bit Arm platforms that run some form of
Linux (but not Android). Those targets are:

* `arm-unknown-linux-gnueabi`
* `arm-unknown-linux-gnueabihf`
* `arm-unknown-linux-musleabi`
* `arm-unknown-linux-musleabihf`
* [`armeb-unknown-linux-gnueabi`](armeb-unknown-linux-gnueabi.md)
* `armv4t-unknown-linux-gnueabi`
* [`armv5te-unknown-linux-gnueabi`](armv5te-unknown-linux-gnueabi.md)
* `armv5te-unknown-linux-musleabi`
* `armv5te-unknown-linux-uclibceabi`
* [`armv7-unknown-linux-gnueabi`](armv7-unknown-linux-gnueabi-and-gnueabihf.md)
* [`armv7-unknown-linux-gnueabihf`](armv7-unknown-linux-gnueabi-and-gnueabihf.md)
* `armv7-unknown-linux-musleabi`
* `armv7-unknown-linux-musleabihf`
* `armv7-unknown-linux-ohos`
* [`armv7-unknown-linux-uclibceabi`](armv7-unknown-linux-uclibceabi-maintainers-and-requirements.md)
* [`armv7-unknown-linux-uclibceabihf`](armv7-unknown-linux-uclibceabihf.md)
* `thumbv7neon-unknown-linux-gnueabihf`
* `thumbv7neon-unknown-linux-musleabihf`

Some of these targets have dedicated pages and some do not. This is largely
due to historical accident, or the enthusiasm of the maintainers. This
document attempts to cover all the targets, but only in broad terms.

To make sense of this list, the architecture and ABI component of the
`<architecture>-unknown-linux-<abi>` tuple will be discussed separately.

The second part of the tuple is `unknown` because these systems don't come
from any one specific vendor (like `powerpc-ibm-aix` or
`aarch64-apple-darwin`). The third part is `linux`, because this page only
discusses Linux targets.

Source: [`arm-linux`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm-linux.html).
