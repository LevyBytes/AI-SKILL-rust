# Tagging an issue for a notification group, and adding a group

To tag an issue as appropriate for a notification group, you give
[rustbot](https://github.com/rust-lang/triagebot/) a [`ping`](https://forge.rust-lang.org/triagebot/pinging.html) command with the name of the notification group.
For example:

```text
@rustbot ping apple
@rustbot ping arm
@rustbot ping emscripten
@rustbot ping risc-v
@rustbot ping wasi
@rustbot ping wasm
@rustbot ping windows
```

To make some commands shorter and easier to remember, there are aliases,
defined in the [`triagebot.toml`](https://github.com/rust-lang/rust/blob/HEAD/triagebot.toml) file.
For example, all of these commands are equivalent and will ping the Apple group:

```text
@rustbot ping apple
@rustbot ping macos
@rustbot ping ios
```

Keep in mind that these aliases are meant to make humans' life easier.
They might be subject to change.
If you need to ensure that a command
will always be valid, prefer the full invocations over the aliases.

**Note though that this should only be done by compiler team members
or contributors, and is typically done as part of compiler team triage.**

## Adding a notification group

See [Forge](https://forge.rust-lang.org/compiler/notification-groups.html#creating-a-notification-group).

Source: [`about`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/about.md#tagging-an-issue-for-a-notification-group).
