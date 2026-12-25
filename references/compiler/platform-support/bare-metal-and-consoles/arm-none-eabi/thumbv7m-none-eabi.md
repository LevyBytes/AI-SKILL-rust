# `thumbv7m-none-eabi`

* **Tier: 2**
* **Library Support:** core and alloc (bare-metal, `#![no_std]`)

Bare-metal target for CPUs in the [Armv7-M](https://developer.arm.com/documentation/ddi0403/latest/) architecture family, supporting a
subset of the [T32 ISA](https://developer.arm.com/Architectures/T32%20Instruction%20Set%20Architecture).

Processors in this family include the:

* [Arm Cortex-M3](https://developer.arm.com/Processors/Cortex-M3)

See [`arm-none-eabi`](target-list.md) for information applicable to all
`arm-none-eabi` targets.

This target uses the soft-float ABI: functions which take `f32` or `f64` as
arguments will have those values packed into integer registers. This is the
only option because there is no FPU support in [Armv7-M](https://developer.arm.com/documentation/ddi0403/latest/).

## Target maintainers

- [Rust Embedded Devices Working Group Arm Team](https://github.com/rust-embedded/wg?tab=readme-ov-file#the-arm-team)
- [arm-maintainers](https://github.com/rust-lang/team/blob/master/teams/arm-maintainers.toml) ([rust@arm.com](mailto:rust@arm.com))
    - Use `@rustbot ping arm-maintainers` to ping us

## Target CPU and Target Feature options

See [the bare-metal Arm
docs](target-cpu-and-target-feature.md) for details on how
to use these flags.

### Table of supported CPUs

| CPU        | FPU | Target CPU  | Target Features       |
| ---------- | --- | ----------- | --------------------- |
| Cortex-M3  | No  | `cortex-m3` | None                  |

### Arm Cortex-M3

The target CPU option is `cortex-m3`.

There are no relevant feature flags, and the FPU is not available.

Source: [`thumbv7m-none-eabi`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/thumbv7m-none-eabi.html).
