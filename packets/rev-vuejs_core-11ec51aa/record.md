# Record for vuejs/core@e6544ac2

## Revert commit 11ec51aa5a7914745fee10ed2b9f9464fab4d02c
https://github.com/vuejs/core/commit/11ec51aa5a7914745fee10ed2b9f9464fab4d02c

```
Revert "fix(compiler-core): correctly handle ts type assertions in expression…" (#14062)

This reverts commit e6544ac292b5b473274f87cdb83ebeac3e7e61a4.
Close #14060
```

## Pull request #14062: Revert "fix(compiler-core): remove types for expressions"
https://github.com/vuejs/core/pull/14062

Reverts vuejs/core#13397
Close #14060

<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

* **Tests**
  * Removed test case for expression type casting

* **Chores**
  * Refactored internal expression transformation logic to streamline identifier text processing while maintaining existing functionality

<!-- end of auto-generated comment: release notes by coderabbit.ai -->

- @coderabbitai[bot] (2025-11-06T12:42:22Z): <!-- This is an auto-generated comment: summarize by coderabbit.ai -->
<!-- walkthrough_start -->

## Walkthrough

The PR simplifies Vue compiler expression transformation logic by removing TypeScript node-type conditional gating and adjusting leading/trailing text handling around identifiers, along with removing a corresponding test case.

## Changes

| Cohort / File(s) | Summary |
|---|---|
| **Test removal** <br> `packages/compiler-core/__tests__/transforms/transformExpressions.spec.ts` | Removes single "expression with type" test case that verified casting expressions to types and resulting snapshot behavior. |
| **Transform logic simplification** <br> `packages/compiler-core/src/transforms/transformExpression.ts` | Removes TS_NODE_TYPES import and conditional gating; refactors processExpression to always prefix identifiers and handle trailing text without TypeScript node-type checks, eliminating special-case behavior for first identifier and conditional trailing text preservation. |

## Estimated code review effort

🎯 3 (Moderate) | ⏱️ ~20 minutes

- **Logic behavior change**: The removal of TS_NODE_TYPES conditionals alters how leading/trailing text is emitted in compound expressions; requires validation that the new always-prefix approach produces correct output across existing test cases.
- **Interdependency with removed test**: Ensure the deleted test case doesn't represent important edge-case coverage that should be preserved or migrated elsewhere.

## Possibly related PRs

- vuejs/core#13397: Makes opposing changes to TS_NODE_TYPES gating and the "expression with type" test case; directly related reversal or conflict resolution.

## Suggested labels

`scope: compiler`, `ready for review`

## Poem

> 🐰 No more TypeScript node gates to mind,
> Identifiers prefixed, cleanly designed,
> Trailing text flows where it should go,
> Simpler logic, a lighter show!

<!-- walkthrough_end -->


<!-- pre_merge_checks_walkthrough_start -->

## Pre-merge checks and finishing touches
<details>
<summary>✅ Passed checks (3 passed)</summary>

|     Check name     | Status   | Explanation                                                                                                                                                                                     |
| :----------------: | :------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|  Description Check | ✅ Passed | Check skipped - CodeRabbit’s high-level summary is enabled.                                                                                                                                     |
|     Title check    | ✅ Passed | The title accurately describes the main change: reverting a previous commit that removed types for expressions in compiler-core, which aligns with the actual changes shown in the raw summary. |
| Docstring Coverage | ✅ Passed | Docstring coverage is 100.00% which is sufficient. The required threshold is 80.00%.                                                                                                            |

</details>

<!-- pre_merge_checks_walkthrough_end -->

<!-- finishing_touch_checkbox_start -->

<details>
<summary>✨ Finishing touches</summary>

- [ ] <!-- {"checkboxId": "7962f53c-55bc-4827-bfbf-6a18da830691"} --> 📝 Generate docstrings
<details>
<summary>🧪 Generate unit tests (beta)</summary>

- [ ] <!-- {"checkboxId": "f47ac10b-58cc-4372-a567-0e02b2c3d479", "radioGroupId": "utg-output-choice-group-unknown_comment_id"} -->   Create PR with unit tests
- [ ] <!-- {"checkboxId": "07f1e7d6-8a8e-4e23-9900-8731c2c87f58", "radioGroupId": "utg-output-choice-group-unknown_comment_id"} -->   Post copyable unit tests in a comment
- [ ] <!-- {"checkboxId": "6ba7b810-9dad-11d1-80b4-00c04fd430c8", "radioGroupId": "utg-output-choice-group-unknown_comment_id"} -->   Commit unit tests in branch `revert-13397-fix-expression-core`

</details>

</details>

<!-- finishing_touch_checkbox_end -->


---

<details>
<summary>📜 Recent review details</summary>

**Configuration used**: CodeRabbit UI

**Review profile**: CHILL

**Plan**: Pro

<details>
<summary>📥 Commits</summary>

Reviewing files that changed from the base of the PR and between 5cf0097f333ae6230cf30052361e88b8637d2b02 and 3899301a1db2cb33ec9bfb02ee950bcc9fa1cee2.

</details>

<details>
<summary>⛔ Files ignored due to path filters (1)</summary>

* `packages/compiler-core/__tests__/transforms/__snapshots__/transformExpressions.spec.ts.snap` is excluded by `!**/*.snap`

</details>

<details>
<summary>📒 Files selected for processing (2)</summary>

* `packages/compiler-core/__tests__/transforms/transformExpressions.spec.ts` (0 hunks)
* `packages/compiler-core/src/transforms/transformExpression.ts` (2 hunks)

</details>

<details>
<summary>💤 Files with no reviewable changes (1)</summary>

* packages/compiler-core/__tests__/transforms/transformExpressions.spec.ts

</details>

<details>
<summary>🔇 Additional comments (2)</summary><blockquote>

<details>
<summary>packages/compiler-core/src/transforms/transformExpression.ts (2)</summary><blockquote>

`375-377`: **Verify trailing text handling for TypeScript expressions.**

The trailing text assembly logic is correct and straightforward. However, the enriched summary indicates that a "TS-node conditional gate" was removed from this section. Please verify that TypeScript expressions with trailing type syntax (e.g., type assertions, non-null assertions like `foo!`, or type annotations) are handled correctly.




Consider adding test coverage for expressions with TypeScript-specific trailing syntax if not already present.

---

`356-359`: ****

The review comment's concerns do not apply to the code being reviewed. TS_NODE_TYPES is not imported or used in `transformExpression.ts`, and the leading text assembly logic at lines 356-359 contains no TS-specific conditionals. The enriched summary's claim that "TS node types involved" conditionals were removed from this file is inaccurate—there were no such conditionals in the code under review. The code correctly handles compound expression assembly for all expression types without special TypeScript casing.

> Likely an incorrect or invalid review comment.

</blockquote></details>

</blockquote></details>

</details>

<!-- tips_start -->

---



<sub>Comment `@coderabbitai help` to get the list of available commands and usage tips.</sub>

<!-- tips_end -->

<!-- internal state start -->


<!-- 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 -->

<!-- internal state end -->

- @github-actions[bot] (2025-11-06T12:43:03Z): ## Size Report

### Bundles

| File                       | Size   | Gzip    | Brotli  |
| -------------------------- | ------ | ------- | ------- |
| runtime-dom.global.prod.js | 103 kB | 38.9 kB | 35 kB   |
| vue.global.prod.js         | 161 kB | 58.8 kB | 52.3 kB |


### Usages

| Name                  | Size    | Gzip    | Brotli  |
| --------------------- | ------- | ------- | ------- |
| createApp (CAPI only) | 46.9 kB | 18.3 kB | 16.8 kB |
| createApp             | 55 kB   | 21.4 kB | 19.6 kB |
| createSSRApp          | 59.3 kB | 23.1 kB | 21.1 kB |
| defineCustomElement   | 60.6 kB | 23.1 kB | 21.1 kB |
| overall               | 69.3 kB | 26.6 kB | 24.3 kB |


<!-- VUE_CORE_SIZE -->
<!-- VUE_CORE_SIZE -->

- @pkg-pr-new[bot] (2025-11-06T12:43:17Z): 
[Open in StackBlitz](https://pkg.pr.new/template/f857d649-0efd-4584-938f-7c23553f1f0d)


<details><summary><b>@vue/compiler-core</b></summary><p>

```
npm i https://pkg.pr.new/@vue/compiler-core@14062
```

</p></details>
      
    

<details><summary><b>@vue/compiler-dom</b></summary><p>

```
npm i https://pkg.pr.new/@vue/compiler-dom@14062
```

</p></details>
      
    

<details><summary><b>@vue/compiler-sfc</b></summary><p>

```
npm i https://pkg.pr.new/@vue/compiler-sfc@14062
```

</p></details>
      
    

<details><summary><b>@vue/compiler-ssr</b></summary><p>

```
npm i https://pkg.pr.new/@vue/compiler-ssr@14062
```

</p></details>
      
    

<details><summary><b>@vue/reactivity</b></summary><p>

```
npm i https://pkg.pr.new/@vue/reactivity@14062
```

</p></details>
      
    

<details><summary><b>@vue/runtime-core</b></summary><p>

```
npm i https://pkg.pr.new/@vue/runtime-core@14062
```

</p></details>
      
    

<details><summary><b>@vue/runtime-dom</b></summary><p>

```
npm i https://pkg.pr.new/@vue/runtime-dom@14062
```

</p></details>
      
    

<details><summary><b>@vue/server-renderer</b></summary><p>

```
npm i https://pkg.pr.new/@vue/server-renderer@14062
```

</p></details>
      
    

<details><summary><b>@vue/shared</b></summary><p>

```
npm i https://pkg.pr.new/@vue/shared@14062
```

</p></details>
      
    

<details><summary><b>vue</b></summary><p>

```
npm i https://pkg.pr.new/vue@14062
```

</p></details>
      
    

<details><summary><b>@vue/compat</b></summary><p>

```
npm i https://pkg.pr.new/@vue/compat@14062
```

</p></details>
      
    

_commit: <a href="https://github.com/vuejs/core/runs/54687778148"><code>3899301</code></a>_


- @volarname (2025-11-07T06:48:40Z): please any ETA for vue hotfix version?

## Issue #14060: Regression in 3.5.23: fails to parse ! in typescript
https://github.com/vuejs/core/issues/14060
state: closed

### Vue version

3.5.23

### Link to minimal reproduction

https://github.com/cyberalien/vue-3-5-23-bug

### Steps to reproduce

Run `npm run build`

### What is expected?

Expected to to compile

### What is actually happening?

```
error during build:
[vite:esbuild] Transform failed with 1 error:
/bug-test/src/App.vue?vue&type=script&setup=true&lang.ts:22:2: ERROR: Expected "]" but found "}"
file: /bug-test/src/App.vue?vue&type=script&setup=true&lang.ts:22:2

Expected "]" but found "}"
20 |    return (_openBlock(), _createElementBlock("p", {
21 |      "data-foo": data[key.value
22 |    }, "Test", 8, _hoisted_1))
   |    ^
23 |  }
24 |  }

    at failureErrorWithLog (/bug-test/node_modules/esbuild/lib/main.js:1467:15)
    at /bug-test/node_modules/esbuild/lib/main.js:736:50
    at responseCallbacks.<computed> (/bug-test/node_modules/esbuild/lib/main.js:603:9)
    at handleIncomingPacket (/bug-test/node_modules/esbuild/lib/main.js:658:12)
    at Socket.readFromStdout (/bug-test/node_modules/esbuild/lib/main.js:581:7)
    at Socket.emit (node:events:519:28)
    at addChunk (node:internal/streams/readable:561:12)
    at readableAddChunkPushByteMode (node:internal/streams/readable:512:3)
    at Readable.push (node:internal/streams/readable:392:5)
    at Pipe.onStreamRead (node:internal/stream_base_commons:189:23)
ERROR: "build-only" exited with 1.
```

### System Info

```shell
System:
    OS: macOS 26.1
    CPU: (10) arm64 Apple M5
    Memory: 640.25 MB / 24.00 GB
    Shell: 5.9 - /bin/zsh
  Binaries:
    Node: 22.21.0 - /Users/slava/.nvm/versions/node/v22.21.0/bin/node
    npm: 10.9.4 - /Users/slava/.nvm/versions/node/v22.21.0/bin/npm
    pnpm: 9.15.9 - /Users/slava/.nvm/versions/node/v22.21.0/bin/pnpm
    bun: 1.3.1 - /Users/slava/.bun/bin/bun
  Browsers:
    Chrome: 142.0.7444.60
    Firefox: 144.0.2
    Firefox Nightly: 146.0a1
    Safari: 26.1
    Safari Technology Preview: 26.0
  npmPackages:
    vue: ^3.5.22 => 3.5.23
```

### Any additional comments?

Bug is triggered by `!` on line 12 of App.vue

That's valid TypeScript syntax, even though it doesn't make sense in this code because this is reduced test case to show bug.

Worked fine in 3.5.22

- @mat813 (2025-11-06T08:14:47Z): I think it's the same issue, what I have is this code:

```vue
      <VtigerInput
        v-for="field of fields"
        :key="field.name"
        v-model="user[field.name as keyof typeof user] as string"
        :field="field"
      />
```

That now gives this error:

```
Expected "]" but found ":"
243 |            key: field.name,
244 |            modelValue: _unref(user)[field.name,
245 |            "onUpdate:modelValue": ($event: any) => ((_unref(user)[field.name) = $event),
    |                                 ^
246 |            field: field
247 |          }, null, 8, ["modelValue", "onUpdate:modelValue", "field"]))
```


- @cyberalien (2025-11-06T08:16:50Z): Yes, it is the same issue: last character `]` is removed from property value where TypeScript is used

- @AaronDewes (2025-11-06T09:09:49Z): This appears to have been caused by https://github.com/vuejs/core/pull/13397. Reverting this locally fixes the failure.

- @cyberalien (2025-11-06T09:18:29Z): Tests to add to `packages/compiler-core/__tests__/transforms/transformExpressions.spec.ts` to show bug:

```js
 test('expression without type casting', () => {
    const { code } = compile(`<div :data-foo="bar[baz]"></div>`)
    expect(code).toMatch(`{
    "data-foo": _ctx.bar[_ctx.baz]
  }`)
  })

  test('expression with type casting', () => {
    const { code } = compile(`<div :data-foo="bar[baz] as string"></div>`)
    expect(code).toMatch(`{
    "data-foo": _ctx.bar[_ctx.baz]
  }`)
  })
```
But I have no idea how to fix that.

- @AaronDewes (2025-11-06T09:57:17Z): The Vapor compiler in 3.6.0-alpha.3 seems to not have this issue, even though it contains #13395, which seems to be a nearly identical change.

- @bram-pkg (2025-11-06T09:57:23Z): I believe this is happening because of the slice on the string here: https://github.com/vuejs/core/pull/13397/files#diff-4159ce11acf9eca18d86c2fd3dbb37946bd01f074c892e9334523a12a2875d8bR359

The test only checks if `<string>(myvar)` works, not `myvar as string`

- @negezor (2025-11-06T10:22:19Z): > The Vapor compiler in 3.6.0-alpha.3 seems to not have this issue

@AaronDewes I checked, and 3.6.0-alpha.3 has this issue. I had to roll back to 3.6.0-alpha.2.



- @AaronDewes (2025-11-06T10:39:50Z): > > The Vapor compiler in 3.6.0-alpha.3 seems to not have this issue
> 
> [@AaronDewes](https://github.com/AaronDewes) I checked, and 3.6.0-alpha.3 has this issue. I had to roll back to 3.6.0-alpha.2.

Are you using the vapor compiler?

I tried in the playground, and alpha 3 fails [without Vapor mode](https://play.vuejs.org/#eNp9kcFOAjEQhl9l7AkSXFSMh3UxUcNBD2KUmzWmLLOwsNs27SxiCO/utBuQg+E2nfln+v0zW3FvbbJuUKQi87krLYFHaixUSs+HUpCX4k7qsrbGEWwhN7VtCGc9cFjADgpnapCCJ0hxK7XUudGeYKZIwRC2UgMUxqRw2QvhVLkUrjjcsbZVrvCHhfuxnU4Xhncwni4xp4RrvhNGdRO/KAvqdLvcl/VbUMbiB2FtK0XIL4DMQhr05/wnw4fwg4d8nrGJCXrK+pZ1Wf+oSfTYI6MU5TxZeqN5EZFaisBUVujGlkpGlSJt/YSaqirz/Rxz5BqM5mLPAvPVP/ml34ScFK8OPbo1b+tQI+XmSG159P6CG44PxdrMmorVJ4pv6E3VBMZW9tDoGWMf6SLtUzxhqecTP9oQar83FUCDchf18ZaPJ6z/4Q6S69jH5+Qtfq3RhZm8wEFyk1ycq8ouVDIQu1/l08kv), but succeeds [if I enable vapor mode](https://play.vuejs.org/#eNp9UcFOwkAQ/ZVxT5BgUTEeaiFR40EPYpSba8xSplBodze7U8QQ/t3ZbUAOhlNn5715fW9mK+6sTdYNilRkPnelJfBIjYVK6flQCvJSwFpZ40ZSlzV/CbaQm9o2hLMeOCxgB4UzNUjBOlLcSi11brQnmClSMISt1ACFMSlc9kI5VS6FKy53zG2ZK/xh4l620+nCcATj6RJzShjznSDVTfyiLKjT7fJc1m/tsi1+ENa2UoT8AsgspIF/zv/kCKH8YJHPMylGE/SU9S3zsv7RkOhxUrZSlPNk6Y3mdUTXUgRPZYVubKlkq1KkbZ6Aqaoy38+xR67BGC7OLDBf/dNf+k3oSfHq0KNb87YOGCk3R2rhx/cX3HB9AGszaypmnwDf0JuqCR5b2n2jZ2z7iBfdPsUTlno+8Y8bQu33oYLRwNxFfrzlw4nof3YHyXWc43PyFr/W6IImL3CQ3CQX56qyC5UMxO4XW9nLdw==).

(Please note: For some reason, the Vapor playground link only works if I make an edit in the editor, otherwise it fails for me, but the edit can be anything, including adding a comment or a space)

- @negezor (2025-11-06T12:20:38Z): > Are you using the vapor compiler?

Nope. I misunderstood. I meant that issue is also present in 3.6.0-alpha.3

- @zhiyuanzmj (2025-11-06T12:32:29Z): Sorry, I shouldn't have removed TypeScript in the expression. https://github.com/vuejs/core/pull/13397 should be revert.

- @scottbedard (2025-11-06T19:59:07Z): Interestingly, this doesn't always cause compilation to fail. With text nodes it produces unexpected output

[3.5.22](https://play.vuejs.org/#eNp9kUFPwzAMhf9KyGUgTZ3Y4DKVSYB2gAMg4BgJVZ3XdqROlDilUul/x2nZ2AHtlrz37HyxO3lrbdIEkEuZ+txVloQHClboDIsbJckruVK4DZhTZVAQeDq/WApPrsJCfIuAG9hWCBvRKRTCcbFDMSlBazNR2CtMZ2NjbsMXgtrqjIBvQqTl5arrfpueib5PZ6zEkqOYnDJFbnBbFcnOG2TU4Sklc1PbSoN7tpGNSZcjRPQyfv/rcdDIBZju9byE/PMffefbqCn54sCDa0DJg0eZK4BGe/32BC2fD2ZtNkFz+oT5Ct7oEBnH2B0PjbGPcgPtQ22NIx7ru1+3BOj3n4qgMdkPeSV5X/cnvv6Hu0iuhjreA0/xowEXe/IAF8l1Mp/L/ge7G6iw) &rarr; [3.5.23](https://play.vuejs.org/#eNp9kUFPwzAMhf+KyQWQpk4wuExlEqAd4AAIOEZCVed1HakTJc6YVPrfcVo2dkC7Je89O1/sVt06l20iqqnKQ+lrxxCQowNTUHWjFQetZpqWkUquLQFj4LPzKQT2NVXwDZEWuKwJF9BqAvBS7AlOV2iMPdXUacrHQ2NpIxfGxpmCUW4A+epi1ra/TU+g6/KxKKnkIKZGQlFaWtZVtg6WBLV/SqvSNq426J9dYhPS6QCRvELe/3rsNfYRRzu9XGH5+Y++DtukafXiMaDfoFZ7jwtfIQ/2/O0Jt3Lem41dRCPpI+YrBmtiYhxidzI0wT7I9bQPjbOeZazvYb5lpLD7VAJNya7PayX7uj/y9T/cSXbV18keZIofG/Sppwxwkl1nlxPV/QC7Hqix)
