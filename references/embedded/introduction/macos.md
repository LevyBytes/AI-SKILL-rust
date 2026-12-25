# macOS: installing with Homebrew or MacPorts

All the tools can be installed using [Homebrew](http://brew.sh/) or [MacPorts](https://www.macports.org/):

## Install tools with [Homebrew](http://brew.sh/)

``` text
$ # GDB
$ brew install arm-none-eabi-gdb

$ # OpenOCD
$ brew install openocd

$ # QEMU
$ brew install qemu
```

> **NOTE** If OpenOCD crashes you may need to install the latest version using: 

```text
$ brew install --HEAD openocd
```

## Install tools with [MacPorts](https://www.macports.org/)

``` text
$ # GDB
$ sudo port install arm-none-eabi-gcc

$ # OpenOCD
$ sudo port install openocd

$ # QEMU
$ sudo port install qemu
```

That's all! Go to the [next section](verify-installation.md).

Source: [`macos`](https://doc.rust-lang.org/1.100.1/embedded-book/intro/install/macos.html). CC BY-SA 4.0, split and reformatted.
