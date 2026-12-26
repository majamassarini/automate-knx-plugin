<!--
SPDX-FileCopyrightText: 2026 Maja Massarini
SPDX-License-Identifier: AGPL-3.0-only
-->

# Contributing to automate-knx-plugin

Pull requests are welcome. Thank you for helping!

## Before your first pull request: the CLA

automate-knx-plugin is published under the GNU Affero General Public License v3 (`AGPL-3.0-only`), and may also be offered under a commercial license. The agreement makes that possible: you keep the copyright in your work, and allow the maintainer to distribute it under the AGPL and under other licenses too.

Every contributor accepts the [Contributor License Agreement](https://github.com/majamassarini/automate-home/blob/main/CLA.md) once, for all the automate-home projects: tick the box "I agree to the Contributor License Agreement" in your first pull request's description (the template has it). A pull request isn't merged until every author of its commits has accepted.

## Making a change

- Open an issue first for anything bigger than a small fix.
- Every Python file starts with an SPDX header (see the README's License section); a new file carries the year it was created.
- Run `pre-commit run --all-files` before you push: it also checks the licence headers (`reuse lint`).
- Add tests for what you change.

## Changes to CI and tool configuration

A pull request that changes `.github/`, `.fullsend/`,
`.pre-commit-config.yaml`, `.devcontainer/`, `.claude/` or `.vscode/`
needs an extra review: its `sensitive-paths` check stays red until the
maintainer has reviewed it. Changes to `.claude/` and `.vscode/` aren't
accepted. See [how pull requests are
reviewed](https://github.com/majamassarini/automate-home/blob/main/CONTRIBUTING.md#reviewing-pull-requests).
