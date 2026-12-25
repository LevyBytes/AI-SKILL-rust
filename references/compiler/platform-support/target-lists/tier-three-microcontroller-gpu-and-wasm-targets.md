# Tier 3 targets for microcontrollers, GPUs, BPF, C-SKY, Hexagon, m68k, WebAssembly and Xtensa

target | std | host | notes
-------|:---:|:----:|-------
[`amdgcn-amd-amdhsa`](../bare-metal-and-consoles/amdgcn-amd-amdhsa.md) | * |  | `-Ctarget-cpu=gfx...` to specify [the AMD GPU](https://llvm.org/docs/AMDGPUUsage.html#processors) to compile for
[`avr-none`](../bare-metal-and-consoles/avr-none.md) | * |  | AVR; requires `-Zbuild-std=core` and `-Ctarget-cpu=...`
[`bpfeb-unknown-none`](../bare-metal-and-consoles/bpf-unknown-none/maintainers-and-requirements.md) | * |  | BPF (big endian)
[`bpfel-unknown-none`](../bare-metal-and-consoles/bpf-unknown-none/maintainers-and-requirements.md) | * |  | BPF (little endian)
[`csky-unknown-linux-gnuabiv2`](../linux/csky-unknown-linux-gnuabiv2.md) | ✓ |  | C-SKY abiv2 Linux (little endian)
[`csky-unknown-linux-gnuabiv2hf`](../linux/csky-unknown-linux-gnuabiv2.md) | ✓ |  | C-SKY abiv2 Linux, hardfloat (little endian)
[`hexagon-unknown-linux-musl`](../linux/hexagon-unknown-linux-musl-maintainers-and-requirements.md) | ✓ |  | Hexagon Linux with musl 1.2.5
[`hexagon-unknown-none-elf`](../bare-metal-and-consoles/hexagon-unknown-none-elf/maintainers-and-requirements.md)| * |  | Bare Hexagon (v60+, HVX)
[`hexagon-unknown-qurt`](../bare-metal-and-consoles/hexagon-unknown-qurt/maintainers-and-requirements.md)| * |  | Hexagon QuRT
[`loongarch64-unknown-linux-ohos`](../bsd-and-unix/unknown-linux-ohos/maintainers-and-requirements.md) | ✓ |  | LoongArch64 OpenHarmony
[`m68k-unknown-linux-gnu`](../linux/m68k-unknown-linux-gnu.md) | ? |  | Motorola 680x0 Linux
[`m68k-unknown-none-elf`](../bare-metal-and-consoles/m68k-unknown-none-elf.md) |  |  | Motorola 680x0
`msp430-none-elf` | * |  | 16-bit MSP430 microcontrollers
[`wasm64-unknown-unknown`](../webassembly/wasm64-unknown-unknown.md) | ? |  | WebAssembly
[`wasm32-wali-linux-musl`](../webassembly/wasm32-wali-linux.md) | ? |  | WebAssembly with [WALI](https://github.com/arjunr2/WALI)
[`xtensa-esp32-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | Xtensa ESP32
[`xtensa-esp32-none-elf`](../bare-metal-and-consoles/xtensa-none-elf.md) | * |  | Xtensa ESP32
[`xtensa-esp32s2-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | Xtensa ESP32-S2
[`xtensa-esp32s2-none-elf`](../bare-metal-and-consoles/xtensa-none-elf.md) | * |  | Xtensa ESP32-S2
[`xtensa-esp32s3-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | Xtensa ESP32-S3
[`xtensa-esp32s3-none-elf`](../bare-metal-and-consoles/xtensa-none-elf.md) | * |  | Xtensa ESP32-S3

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-3).
