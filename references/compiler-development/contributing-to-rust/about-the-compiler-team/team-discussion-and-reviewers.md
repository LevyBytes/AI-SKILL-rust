# The compiler team: who it is, where it talks and who reviews what

## About the compiler team

> NOTE:
> There exists much detail about the team [on Forge](https://forge.rust-lang.org/compiler), making most of the following obsolete.

rustc is maintained by the [Rust compiler team](https://www.rust-lang.org/governance/teams/compiler).
The people who belong to
this team collectively work to track regressions and implement new features.
Members of the Rust compiler team are people who have made significant
contributions to rustc and its design.

## Discussion

Currently the compiler team chats in Zulip:

- Team chat occurs in the [`t-compiler`](https://rust-lang.zulipchat.com/#narrow/stream/131828-t-compiler) stream on the Zulip instance
- There are also a number of other associated Zulip channels,
  such as [`t-compiler/help`](https://rust-lang.zulipchat.com/#narrow/stream/182449-t-compiler.2Fhelp), where people can ask for help
  with rustc development, or [`t-compiler/meetings`](https://rust-lang.zulipchat.com/#narrow/stream/238009-t-compiler.2Fmeetings),
  where the team holds their weekly triage and steering meetings.

## Reviewers

If you're interested in figuring out who can answer questions about a
particular part of the compiler, or you'd just like to know who works on what,
check out [triagebot.toml's assign section](https://github.com/rust-lang/rust/blob/HEAD/triagebot.toml).
It contains a listing of the various parts of the compiler and a list of people
who are reviewers of each part.

Source: [`compiler-team`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-team.md).
