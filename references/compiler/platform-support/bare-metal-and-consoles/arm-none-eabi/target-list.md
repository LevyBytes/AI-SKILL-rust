# `{arm,thumb}*-none-eabi(hf)?`: Common Target Details and target list

This documentation covers details that apply to a range of bare-metal targets
for 32-bit Arm CPUs. The `arm-none-eabi` flavor of the GNU compiler toolchain is
often used to assist compilation to these targets.

Details that apply only to only a specific target in this group are covered in
their own document.

## Tier 2 Target List

- Arm A-Profile Architectures
  - [`armv7a-none-eabi` and `armv7a-none-eabihf`](armv7a-none-eabi-and-thumbv7a-none-eabi.md)
  - [`thumbv7a-none-eabi` and `thumbv7a-none-eabihf`](armv7a-none-eabi-and-thumbv7a-none-eabi.md)
- Arm R-Profile Architectures
  - [`armv7r-none-eabi` and `armv7r-none-eabihf`](armv7r-none-eabi-and-thumbv7r-none-eabi.md)
  - [`armebv7r-none-eabi` and `armebv7r-none-eabihf`](armebv7r-none-eabi-and-armebv7r-none-eabihf.md)
  - [`armv8r-none-eabihf`](armv8r-none-eabihf-and-thumbv8r-none-eabihf.md)
  - [`thumbv7r-none-eabi` and `thumbv7r-none-eabihf`](armv7r-none-eabi-and-thumbv7r-none-eabi.md)
  - [`thumbv8r-none-eabihf`](armv8r-none-eabihf-and-thumbv8r-none-eabihf.md)
- Arm M-Profile Architectures
  - [`thumbv6m-none-eabi`](thumbv6m-none-eabi.md)
  - [`thumbv7m-none-eabi`](thumbv7m-none-eabi.md)
  - [`thumbv7em-none-eabi` and `thumbv7em-none-eabihf`](thumbv7em-none-eabi-and-thumbv7em-none-eabihf.md)
  - [`thumbv8m.base-none-eabi`](thumbv8m-base-none-eabi.md)
  - [`thumbv8m.main-none-eabi` and `thumbv8m.main-none-eabihf`](thumbv8m-main-none-eabi.md)
- *Legacy* Arm Architectures
  - None

## Tier 3 Target List

- Arm A-Profile Architectures
  - None
- Arm R-Profile Architectures
  - None
- Arm M-Profile Architectures
  - None
- *Legacy* Arm Architectures
  - [`armv4t-none-eabi` and `thumbv4t-none-eabi`](armv4t-none-eabi-thumbv4t-none-eabi.md)
  - [`armv5te-none-eabi` and `thumbv5te-none-eabi`](armv5te-none-eabi.md)
  - [`armv6-none-eabi`, `armv6-none-eabihf`, `thumbv6-none-eabi`](armv6-none-eabi-and-thumbv6-none-eabi.md)

Source: [`arm-none-eabi`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm-none-eabi.html).
