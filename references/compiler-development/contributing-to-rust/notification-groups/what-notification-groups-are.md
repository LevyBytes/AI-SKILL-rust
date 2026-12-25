# Notification groups: purpose, list and suitable issues

The **notification groups** are an easy way to help out with rustc in a
"piece-meal" fashion, without committing to a larger project.
Notification groups are **[easy to join](joining-a-notification-group.md)** (just submit a PR!)
and joining does not entail any particular commitment.

Once you [join a notification group](joining-a-notification-group.md), you will be added to
a list that receives pings on github whenever a new issue is found
that fits the notification group's criteria.
If you are interested, you can then [claim the issue](https://forge.rust-lang.org/triagebot/issue-assignment.html) and start working on it.

Of course, you don't have to wait for new issues to be tagged!
If you prefer, you can use the GitHub label for a notification group to
search for existing issues that haven't been claimed yet.

## List of notification groups

Here's the list of the notification groups:

- [Apple](operating-system-groups-windows-apple-and-linux.md)
- [ARM](processor-groups-arm-loongarch-risc-v-and-gpu.md)
- [Emscripten](webassembly-emscripten-and-wasi-groups.md)
- [Fuchsia](operating-system-groups-windows-apple-and-linux.md)
- [LoongArch](processor-groups-arm-loongarch-risc-v-and-gpu.md)
- [RISC-V](processor-groups-arm-loongarch-risc-v-and-gpu.md)
- [WASI](webassembly-emscripten-and-wasi-groups.md)
- [WebAssembly](webassembly-emscripten-and-wasi-groups.md)
- [Windows](operating-system-groups-windows-apple-and-linux.md)
- [Rust for Linux](operating-system-groups-windows-apple-and-linux.md)
- [GPU target](processor-groups-arm-loongarch-risc-v-and-gpu.md)

## What issues are a good fit for notification groups?

Notification groups tend to get pinged on **isolated** bugs,
particularly those of **middle priority**:

- By **isolated**, we mean that we do not expect large-scale refactoring
  to be required to fix the bug.
- By **middle priority**, we mean that we'd like to see the bug fixed,
  but it's not such a burning problem that we are dropping everything else to fix it.
  The danger with such bugs, of course, is that they
  can accumulate over time, and the role of the notification group is
  to try and stop that from happening!

Source: [`about`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/about.md).
