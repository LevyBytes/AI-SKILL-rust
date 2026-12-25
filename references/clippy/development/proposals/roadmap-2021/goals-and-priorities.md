# Roadmap 2021: goals, motivation, priorities and drawbacks

## Summary

This Roadmap lays out the plans for Clippy in 2021:

- Improving usability and reliability
- Improving experience of contributors and maintainers
- Develop and specify processes

Members of the Clippy team will be assigned tasks from one or more of these
topics. The team member is then responsible to complete the assigned tasks. This
can either be done by implementing them or by providing mentorship to interested
contributors.

## Motivation

With the ongoing growth of the Rust language and with that of the whole
ecosystem, also Clippy gets more and more users and contributors. This is good
for the project, but also brings challenges along. Some of these challenges are:

- More issues about reliability or usability are popping up
- Traffic is hard to handle for a small team
- Bigger projects don't get completed due to the lack of processes and/or time
  of the team members

Additionally, according to the [Rust Roadmap 2021](https://github.com/rust-lang/rfcs/pull/3037), clear processes should be
defined by every team and unified across teams. This Roadmap is the first step
towards this.

## Explanation

This section will explain the things that should be done in 2021. It is
important to note, that this document focuses on the "What?", not the "How?".
The later will be addressed in follow-up tracking issue, with an assigned team
member.

The following is split up in two major sections. The first section covers the
user facing plans, the second section the internal plans.

## Prioritization

The most pressing issues for users of Clippy are of course the user facing
issues. So there should be a priority on those issues, but without losing track
of the internal issues listed in this document.

Getting the FP rate of warn/deny-by-default lints under control should have the
highest priority. Other user facing issues should also get a high priority, but
shouldn't be in the way of addressing internal issues.

To better manage the upcoming projects, the basic internal processes, like
meetings, tracking issues and documentation, should be established as soon as
possible. They might even be necessary to properly manage the projects,
regarding the user facing issues.

## Prior Art

### Rust Roadmap

Rust's roadmap process was established by [RFC 1728](https://rust-lang.github.io/rfcs/1728-north-star.html) in 2016. Since then every
year a roadmap was published, that defined the bigger plans for the coming
years. This year roadmap can be found [here](https://github.com/rust-lang/rfcs/pull/3037).

## Drawbacks

### Big Roadmap

This roadmap is pretty big and not all items listed in this document might be
addressed during 2021. Because this is the first roadmap for Clippy, having open
tasks at the end of 2021 is fine, but they should be revisited in the 2022
roadmap.

Source: [`roadmap-2021`](https://doc.rust-lang.org/1.100.1/clippy/development/proposals/roadmap-2021.html).
