# Unstable library features: child processes and exit codes

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `abort_immediate` | `process::abort_immediate`, `process` | [#154601](https://github.com/rust-lang/rust/issues/154601) |
| `command_resolved_envs` | `CommandResolvedEnvs::size_hint`, `process::Command::get_resolved_envs`, `CommandResolvedEnvs::Item` and 4 more | [#149070](https://github.com/rust-lang/rust/issues/149070) |
| `exit_status_error` | `ExitStatusError::stopped_signal`, `ExitStatus::from`, `process::ExitStatusError::code` and 13 more | [#84908](https://github.com/rust-lang/rust/issues/84908) |
| `exitcode_exit_method` | `ExitCode::exit_process` | [#97100](https://github.com/rust-lang/rust/issues/97100) |
| `linux_pidfd` | `PidFd::from_raw_fd`, `PidFd::from`, `os::linux::process::ChildExt::pidfd` and 15 more | [#82971](https://github.com/rust-lang/rust/issues/82971) |
| `process_chroot` | `CommandExt::chroot` | [#141298](https://github.com/rust-lang/rust/issues/141298) |
| `process_exitcode_internals` | no public item | none |
| `process_internals` | no public item | none |
| `process_setsid` | `CommandExt::setsid` | [#105376](https://github.com/rust-lang/rust/issues/105376) |
| `setgroups` | `CommandExt::groups` | [#90747](https://github.com/rust-lang/rust/issues/90747) |
| `stdio_makes_pipe` | `Stdio::makes_pipe` | [#98288](https://github.com/rust-lang/rust/issues/98288) |
| `unix_kill_process_group` | `ChildExt::kill_process_group` | [#156537](https://github.com/rust-lang/rust/issues/156537) |
| `unix_send_signal` | `Child::send_process_group_signal`, `ChildExt::send_signal`, `os::unix::process::ChildExt` and 3 more | [#141975](https://github.com/rust-lang/rust/issues/141975) |
| `windows_process_exit_code_from` | `ExitCodeExt::from_raw`, `ExitCode::from_raw`, `os::windows::process::ExitCodeExt` | [#111688](https://github.com/rust-lang/rust/issues/111688) |
| `windows_process_extensions_async_pipes` | `CommandExt::async_pipes` | [#98289](https://github.com/rust-lang/rust/issues/98289) |
| `windows_process_extensions_desktop` | `CommandExt::desktop` | [#158852](https://github.com/rust-lang/rust/issues/158852) |
| `windows_process_extensions_force_quotes` | `CommandExt::force_quotes` | [#82227](https://github.com/rust-lang/rust/issues/82227) |
| `windows_process_extensions_inherit_handles` | `CommandExt::inherit_handles` | [#146407](https://github.com/rust-lang/rust/issues/146407) |
| `windows_process_extensions_raw_attribute` | `ProcThreadAttributeList::drop`, `ProcThreadAttributeListBuilder::attribute`, `os::windows::process::ProcThreadAttributeList` and 8 more | [#114854](https://github.com/rust-lang/rust/issues/114854) |
| `windows_process_extensions_startupinfo` | `CommandExt::startupinfo_fullscreen`, `CommandExt::startupinfo_untrusted_source`, `CommandExt::startupinfo_force_feedback` | [#141010](https://github.com/rust-lang/rust/issues/141010) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
