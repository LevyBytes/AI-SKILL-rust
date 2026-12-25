# Getting Started: QEMU and the LM3S6965

## Getting Started

In this section we'll walk you through the process of writing, building,
flashing and debugging embedded programs. You will be able to try most of the
examples without any special hardware as we will show you the basics using
QEMU, a popular open-source hardware emulator. The only section where hardware
is required is, naturally enough, the [Hardware](../discovery-board/know-your-hardware.md) section,
where we use OpenOCD to program an [STM32F3DISCOVERY](http://www.st.com/en/evaluation-tools/stm32f3discovery.html).

## QEMU

We'll start writing a program for the [LM3S6965](http://www.ti.com/product/LM3S6965), a Cortex-M3 microcontroller.
We have chosen this as our initial target because it [can be emulated](https://wiki.qemu.org/Documentation/Platforms/ARM#Supported_in_qemu-system-arm) using QEMU
so you don't need to fiddle with hardware in this section and we can focus on
the tooling and the development process.

**IMPORTANT**
We'll use the name "app" for the project name in this tutorial.
Whenever you see the word "app" you should replace it with the name you selected
for your project. Or, you could also name your project "app" and avoid the
substitutions.

Source: [`start`](https://doc.rust-lang.org/1.100.1/embedded-book/start/index.html), [`qemu`](https://doc.rust-lang.org/1.100.1/embedded-book/start/qemu.html). CC BY-SA 4.0, split and reformatted.
