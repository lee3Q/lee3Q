# Lee Sang Gyu · 이상규

**Core maintainer of [Ouroboros](https://github.com/Q00/ouroboros)**

I work on agent runtimes, execution recovery, and verification.

> **I begin with distrust.** When an agent says the work is done, I want to see what ran and what changed.

## What counts as a successful run?

In [Ouroboros](https://github.com/Q00/ouroboros), an agent can show a Python command that writes a file. What if the command never ran?

My first proposal changed several verification rules at once. After a maintainer asked me to narrow the scope, I focused on Python’s `pathlib`. The verifier now requires evidence from the run that the agent wrote to the reported path. I added tests for cases where a write appears only in a quoted argument or a comment. [Original proposal](https://github.com/Q00/ouroboros/pull/1751) · [Merged change and tests](https://github.com/Q00/ouroboros/pull/1764)

The reverse can happen, too. A background job can finish even when the client stops waiting. I bounded how long each poll waits and made it possible to recover the final result from the execution snapshot. [Recovery and timeout tests](https://github.com/Q00/ouroboros/pull/1622)

## More work on Ouroboros

- **Runtime integration** · Added the Zcode backend and LLM adapter. [PR #1568](https://github.com/Q00/ouroboros/pull/1568) · [PR #1595](https://github.com/Q00/ouroboros/pull/1595)
- **Maintenance** · Reviewed provider test fixes and merged a contributor’s logging fix. [Example review](https://github.com/Q00/ouroboros/pull/2753#pullrequestreview-5637796570) · [Example merge](https://github.com/Q00/ouroboros/pull/2710)

<!-- AUTO-PRIMARY:START -->
[133 merged PRs](https://github.com/Q00/ouroboros/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged) in Ouroboros · [Project architecture](https://github.com/Q00/ouroboros/blob/main/docs/how-ouroboros-works.md)
<!-- AUTO-PRIMARY:END -->

## Open source contributions

<!-- AUTO-SUMMARY:START -->
[245 public merged PRs across 42 repositories](https://github.com/search?q=is%3Apr%20author%3Alee3Q%20is%3Amerged%20is%3Apublic%20-user%3Alee3Q&type=pullrequests) outside my personal GitHub namespace.
<!-- AUTO-SUMMARY:END -->

<details>
<summary>Recurring contributions and individual patches</summary>

My main upstream focus is provider streaming and cancellation in Gajae Code.

<!-- AUTO-RECURRING:START -->
- **[Gajae Code](https://github.com/Yeachan-Heo/gajae-code)** · [24 merged PRs](https://github.com/Yeachan-Heo/gajae-code/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)

  Improved event-stream parsing, retry handling, and cancellation. [#7597](https://github.com/Yeachan-Heo/gajae-code/pull/7597) · [#7588](https://github.com/Yeachan-Heo/gajae-code/pull/7588) · [#7347](https://github.com/Yeachan-Heo/gajae-code/pull/7347)

- **[Lancet](https://github.com/duke-git/lancet)** · [16 merged PRs](https://github.com/duke-git/lancet/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)

  Buffered settlement channels in Go promise combinators. [#428](https://github.com/duke-git/lancet/pull/428)

- **[LZ4](https://github.com/lz4/lz4)** · [13 merged PRs](https://github.com/lz4/lz4/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)

  Fixed CLI pass-through and propagated benchmark output failures. [#2062](https://github.com/lz4/lz4/pull/2062) · [#2177](https://github.com/lz4/lz4/pull/2177)



<details>
<summary>More projects with recurring contributions</summary>

- **doxygen** · [5 merged PRs](https://github.com/doxygen/doxygen/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **javalin** · [5 merged PRs](https://github.com/javalin/javalin/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **markdown** · [3 merged PRs](https://github.com/gomarkdown/markdown/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **thinkjs** · [3 merged PRs](https://github.com/thinkjs/thinkjs/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **oh-my-claudecode** · [3 merged PRs](https://github.com/Yeachan-Heo/oh-my-claudecode/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **oh-my-codex** · [3 merged PRs](https://github.com/Yeachan-Heo/oh-my-codex/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **buku** · [2 merged PRs](https://github.com/jarun/buku/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **user-scanner** · [2 merged PRs](https://github.com/kaifcodec/user-scanner/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **ourolabs-web** · [2 merged PRs](https://github.com/Ouro-labs/ourolabs-web/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **sipsorcery** · [2 merged PRs](https://github.com/sipsorcery-org/sipsorcery/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)
- **handlebars-rust** · [2 merged PRs](https://github.com/sunng87/handlebars-rust/pulls?q=is%3Apr%20author%3Alee3Q%20is%3Amerged)

</details>
<!-- AUTO-RECURRING:END -->

### One-off contributions

<!-- AUTO-ONE-OFF:START -->
- **Dexie.js** · [Pass the depth counter into KeyPaths array elements (fixes #2373)](https://github.com/dexie/Dexie.js/pull/2374)
- **Pillow** · [Raise SyntaxError for a SPIDER image within a stack opened directly](https://github.com/python-pillow/Pillow/pull/10425)
- **sqlfluff** · [Hive: Support \`WITH ROLLUP\` and \`WITH CUBE\` in \`GROUP BY\`](https://github.com/sqlfluff/sqlfluff/pull/8974)

<details>
<summary>More projects with one merged PR</summary>

- **calamine** · [xls: return an error on truncated formula tokens](https://github.com/tafia/calamine/pull/852)
- **chrono** · [fix(en): recognize tues as a weekday abbreviation](https://github.com/wanasit/chrono/pull/688)
- **dasel** · [fix(xml): write int, float and bool values as elements](https://github.com/TomWright/dasel/pull/570)
- **dependency-cruiser** · [fix: no empty first line when the first word is wider than the wrap width](https://github.com/sverweij/dependency-cruiser/pull/1121)
- **dust** · [fix(config): reject min-size values that overflow](https://github.com/bootandy/dust/pull/647)
- **fjall** · [fix: restore sequence number counter from the meta keyspace on recovery](https://github.com/fjall-rs/fjall/pull/361)
- **grape** · [Allow scalar custom type fallback after collection coercion](https://github.com/ruby-grape/grape/pull/3109)
- **jsoncpp** · [test: run the jsontestrunner command without a shell](https://github.com/open-source-parsers/jsoncpp/pull/1735)
- **kevin** · [Fix critical device stop, bridge access and demo reporting failures](https://github.com/sergiobuilds/kevin/pull/16)
- **khal** · [Avoid yearless date parsing warnings while preserving parse errors](https://github.com/pimutils/khal/pull/1510)
- **luovell** · [Write template sheet elements in schema order](https://github.com/apache/luovell/pull/1079)
- **opencodex** · [fix(ci): run Bun test batches without GNU timeout](https://github.com/lidge-jun/opencodex/pull/5456)
- **opencommit** · [fix(prompts): prioritize changed lines over diff context (#427)](https://github.com/di-sukharev/opencommit/pull/611)
- **ouroboros-site** · [Clarify uv prerequisite for Claude plugin](https://github.com/Ouro-labs/ouroboros-site/pull/13)
- **ozzo-validation** · [fix: check map key assignability in the right direction](https://github.com/go-ozzo/ozzo-validation/pull/237)
- **pydantic-settings** · [Use each nested model’s byte encoding in CliApp.serialize](https://github.com/pydantic/pydantic-settings/pull/1296)
- **resvg** · [Ignore references from \`display="none"\` elements when detecting circular references](https://github.com/linebender/resvg/pull/1271)
- **sq** · [fix(json): ingest integers above 2^53 without losing precision](https://github.com/neilotoole/sq/pull/1433)
- **Swashbuckle.AspNetCore** · [Fix action-level ConsumesAttribute merging with controller-level instead of overriding](https://github.com/domaindrivendev/Swashbuckle.AspNetCore/pull/4302)
- **sysinfo** · [Fix Linux boot\_time fallback returning uptime instead of an epoch time](https://github.com/GuillaumeGomez/sysinfo/pull/1835)
- **System.IO.Abstractions** · [fix: make MockFileStream flush tolerant of concurrent file deletion](https://github.com/TestableIO/System.IO.Abstractions/pull/1614)
- **trafilatura** · [fix(baseline): skip Discourse topics whose posts are not a list](https://github.com/adbar/trafilatura/pull/1088)
- **Understand-Anything** · [fix(merge): preserve subdomain relationships and recover publication](https://github.com/KnowifyLab/Understand-Anything/pull/763)
- **watermarks-remover** · [fix(container): prune single-quoted and entity-escaped OPF manifest entries for dropped EPUB parts](https://github.com/guillaumemeyer/watermarks-remover/pull/430)

</details>
<!-- AUTO-ONE-OFF:END -->

</details>

## Personal research & writing

I study how people make decisions under uncertainty, especially when what they do diverges from what they expected to do.

<details>
<summary>Research projects and writing</summary>

- [Codbeing](https://github.com/lee3Q/codbeing) compares anticipated choices with actual behavior and records decisions before hindsight can change the account.
- [Human30](https://github.com/lee3Q/human30) simulates how people with different histories and circumstances respond to the same situation.
- [Companion Core](https://github.com/lee3Q/pullim), originally Pullim, explores continuity, consent, and agency in long-running human–agent relationships.
- **Agent environment simulation** extends that research to cooperation and competition under different rules, information, and incentives.

Literature once gave form to something I could not articulate. Writing and building software are how I explore questions I have yet to resolve.

</details>

[LinkedIn](https://www.linkedin.com/in/lee3q/)
