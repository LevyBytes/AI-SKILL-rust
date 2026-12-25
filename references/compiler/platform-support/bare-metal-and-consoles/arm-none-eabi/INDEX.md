# Bare-metal 32-bit Arm: `{arm,thumb}*-none-eabi(hf)`

- Open when finding which target triple belongs to an Arm A, R or M profile architecture, and its tier. [`{arm,thumb}*-none-eabi(hf)?`: Common Target Details and target list](target-list.md).
- Open when choosing between an `arm*` and a `thumb*` target, or when functions of both instruction sets call each other. [`{arm,thumb}*-none-eabi(hf)?`: Instruction Sets A32 (Arm) and T32 (Thumb)](instruction-sets.md).
- Open when setting `-C target-cpu` or `-C target-feature` in Cargo's configuration for a chip that lacks an FPU, DSP or SIMD unit. [`{arm,thumb}*-none-eabi(hf)?`: Target CPU and Target Feature options](target-cpu-and-target-feature.md).
- Open when choosing between `lld` and the GNU linker, building `core` with `build-std`, testing in an emulator, or linking C whose enums have another size. [`{arm,thumb}*-none-eabi(hf)?`: Requirements, building, testing and C code](requirements-building-and-testing.md).
- Open when building for the Game Boy Advance or another Armv4T processor. [`armv4t-none-eabi` / `thumbv4t-none-eabi`](armv4t-none-eabi-thumbv4t-none-eabi.md).
- Open when building bare-metal code for an Armv5TE processor. [`armv5te-none-eabi`](armv5te-none-eabi.md).
- Open when building bare-metal code for an Armv6 processor, such as the Arm11 family. [`armv6-none-eabi*` and `thumbv6-none-eabi`](armv6-none-eabi-and-thumbv6-none-eabi.md).
- Open when building bare-metal code for an Arm Cortex-A processor of the Armv7-A family, including start-up code. [`armv7a-none-eabi*` and `thumbv7a-none-eabi*`](armv7a-none-eabi-and-thumbv7a-none-eabi.md).
- Open when building bare-metal code for a little-endian Arm Cortex-R processor of the Armv7-R family, such as the Cortex-R5. [`armv7r-none-eabi*` and `thumbv7r-none-eabi*`](armv7r-none-eabi-and-thumbv7r-none-eabi.md).
- Open when building bare-metal code for an Armv8-R processor in 32-bit mode, such as the Cortex-R52. [`armv8r-none-eabihf` and `thumbv8r-none-eabihf`](armv8r-none-eabihf-and-thumbv8r-none-eabihf.md).
- Open when building for Cortex-M0, Cortex-M0+ and Cortex-M1 microcontrollers. [`thumbv6m-none-eabi`](thumbv6m-none-eabi.md).
- Open when building for Cortex-M4 and Cortex-M7 microcontrollers, with or without a floating-point unit. [`thumbv7em-none-eabi` and `thumbv7em-none-eabihf`](thumbv7em-none-eabi-and-thumbv7em-none-eabihf.md).
- Open when building for Cortex-M3 microcontrollers. [`thumbv7m-none-eabi`](thumbv7m-none-eabi.md).
- Open when building for Cortex-M23 microcontrollers. [`thumbv8m.base-none-eabi`](thumbv8m-base-none-eabi.md).
- Open when building for Mainline Armv8-M and picking `target-cpu` and `target-feature` from a table by FPU, DSP and MVE. [`thumbv8m.main-none-eabi` and `thumbv8m.main-none-eabihf`: supported CPUs and flags](thumbv8m-main-none-eabi.md).
- Open when a Mainline Armv8-M chip lacks the FPU, DSP or Helium unit that its `target-cpu` turns on. [Arm Cortex-M33, Cortex-M35P, Cortex-M55 and Cortex-M85: optional features and the flags for them](thumbv8m-main-cortex-m33-m35p-m55-and-m85.md).
- Open when building bare-metal code for an Armv7-R processor in big-endian mode. [`armebv7r-none-eabi` and `armebv7r-none-eabihf`](armebv7r-none-eabi-and-armebv7r-none-eabihf.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
