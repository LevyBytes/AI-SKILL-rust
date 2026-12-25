# `thumbv8m.base-none-eabi`

* **Tier: 2**
* **Library Support:** core and alloc (bare-metal, `#![no_std]`)

Bare-metal target for CPUs in the Baseline [Armv8-M](https://developer.arm.com/documentation/ddi0553/latest/) architecture family,
supporting a subset of the [T32 ISA](https://developer.arm.com/Architectures/T32%20Instruction%20Set%20Architecture).

Processors in this family include the:

* [Arm Cortex-M23](https://developer.arm.com/Processors/Cortex-M23)

See [`arm-none-eabi`](target-list.md) for information applicable to all
`arm-none-eabi` targets.

This target uses the soft-float ABI: functions which take `f32` or `f64` as
arguments will have those values packed into integer registers. This is the
only option because there is no FPU support in [Armv8-M](https://developer.arm.com/documentation/ddi0553/latest/) Baseline.

## Target maintainers

- [Rust Embedded Devices Working Group Arm Team](https://github.com/rust-embedded/wg?tab=readme-ov-file#the-arm-team)
- [arm-maintainers](https://github.com/rust-lang/team/blob/master/teams/arm-maintainers.toml) ([rust@arm.com](mailto:rust@arm.com))
    - Use `@rustbot ping arm-maintainers` to ping us

## Target CPU and Target Feature options

See [the bare-metal Arm
docs](target-cpu-and-target-feature.md) for details on how
to use these flags.

### Table of supported CPUs

| CPU         | FPU | Target CPU   | Target Features       |
| ----------- | --- | ------------ | --------------------- |
| Cortex-M23  | No  | `cortex-m23` | None                  |

### Arm Cortex-M23

The target CPU option is `cortex-m23`.

There are no relevant feature flags, and the FPU is not available.

Source: [`thumbv8m.base-none-eabi`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/thumbv8m.base-none-eabi.html).
