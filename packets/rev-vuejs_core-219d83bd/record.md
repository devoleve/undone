# Record for vuejs/core@862f11ee

## Revert commit 219d83bd305ce6fc052941acaaf02e7bc70616a4
https://github.com/vuejs/core/commit/219d83bd305ce6fc052941acaaf02e7bc70616a4

```
Revert "fix(server-renderer): cleanup component effect scopes after SSR render" (#14674)

Close #14669
This reverts commit 862f11ee017d51cb9573a8c0642055b3b17cace8.
```

## Pull request #14674: Revert "fix(server-renderer): cleanup component effect scopes after SSR render"
https://github.com/vuejs/core/pull/14674

Close #14669
Reverts vuejs/core#14548


<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

* **Refactor**
  * Simplified server-side rendering cleanup mechanism; component scope tracking has been removed from the SSR context.
  * Adjusted watcher cleanup handling for server-rendered applications.

* **Breaking Changes**
  * Removed `cleanupContext()` export from the server-renderer package.

* **Tests**
  * Updated server-rendering test assertions to reflect changes in watcher behavior during SSR.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->

- @coderabbitai[bot] (2026-04-03T02:27:42Z): <!-- This is an auto-generated comment: summarize by coderabbit.ai -->
<!-- This is an auto-generated comment: failure by coderabbit.ai -->

> [!CAUTION]
> ## Review failed
> 
> The pull request is closed.

<!-- end of auto-generated comment: failure by coderabbit.ai -->

<details>
<summary>ℹ️ Recent review info</summary>

<details>
<summary>⚙️ Run configuration</summary>

**Configuration used**: defaults

**Review profile**: CHILL

**Plan**: Pro

**Run ID**: `52a2c46c-8b77-4237-81e9-d2883ad886ad`

</details>

<details>
<summary>📥 Commits</summary>

Reviewing files that changed from the base of the PR and between fa23116437250b3fdec41112f276211cb284136e and 8b04f8a56f256159b1cef5169d648b3e45783f46.

</details>

<details>
<summary>📒 Files selected for processing (5)</summary>

* `packages/server-renderer/__tests__/render.spec.ts`
* `packages/server-renderer/__tests__/ssrWatch.spec.ts`
* `packages/server-renderer/src/render.ts`
* `packages/server-renderer/src/renderToStream.ts`
* `packages/server-renderer/src/renderToString.ts`

</details>

</details>

---


<!-- walkthrough_start -->

<details>
<summary>📝 Walkthrough</summary>

## Walkthrough

This PR removes the instance-scope tracking and blanket cleanup mechanism from Vue's SSR system, replacing it with targeted watcher handle cleanup. It reverts the `__instanceScopes` property, eliminates the exported `cleanupContext()` function, and updates tests to reflect the new behavior where watcher handles are cleaned up explicitly rather than via scope disposal.

## Changes

|Cohort / File(s)|Summary|
|---|---|
|**Test Updates** <br> `packages/server-renderer/__tests__/render.spec.ts`|Removed three SSR test cases verifying `onScopeDispose` cleanup and related effect-scope behavior, along with associated imports.|
|**Test Assertions** <br> `packages/server-renderer/__tests__/ssrWatch.spec.ts`|Updated test assertions to expect `ctx.__watcherHandles!.length` to be `1` instead of `0` for `watch` and `watchEffect` with `flush: 'sync'` scenarios.|
|**Type and API Removal** <br> `packages/server-renderer/src/render.ts`|Removed `__instanceScopes` property from `SSRContext` type, eliminated instance scope registration logic in `renderComponentVNode`, and deleted the exported `cleanupContext()` function entirely.|
|**Cleanup Refactoring** <br> `packages/server-renderer/src/renderToStream.ts`, `packages/server-renderer/src/renderToString.ts`|Removed `cleanupContext` imports and replaced blanket scope cleanup with explicit iteration and unwatching of `context.__watcherHandles` handles after rendering completes.|

## Estimated code review effort

🎯 3 (Moderate) | ⏱️ ~20 minutes

## Possibly related PRs

- vuejs/core#14548: Introduced the instance-scope tracking and `cleanupContext()` mechanism in SSR; this PR reverses those changes to fix incorrect `onScopeDispose` triggering during server-side rendering.

## Suggested labels

`ready to merge`, `scope: ssr`, `:hammer: p3-minor-bug`

## Suggested reviewers

- yyx990803

## Poem

> 🐰 *A scope cleanup tale so fine,*  
> *Instance tracking? Not this time!*  
> *Watchers tidied, SSR bright,*  
> *No dispose calls in the night,* 🌙  
> *Server-side now serves just right!*

</details>

<!-- walkthrough_end -->


<!-- finishing_touch_checkbox_start -->

<details>
<summary>✨ Finishing Touches</summary>

<details>
<summary>📝 Generate docstrings</summary>

- [ ] <!-- {"checkboxId": "7962f53c-55bc-4827-bfbf-6a18da830691"} --> Create stacked PR
- [ ] <!-- {"checkboxId": "3e1879ae-f29b-4d0d-8e06-d12b7ba33d98"} --> Commit on current branch

</details>
<details>
<summary>🧪 Generate unit tests (beta)</summary>

- [ ] <!-- {"checkboxId": "f47ac10b-58cc-4372-a567-0e02b2c3d479", "radioGroupId": "utg-output-choice-group-unknown_comment_id"} -->   Create PR with unit tests
- [ ] <!-- {"checkboxId": "6ba7b810-9dad-11d1-80b4-00c04fd430c8", "radioGroupId": "utg-output-choice-group-unknown_comment_id"} -->   Commit unit tests in branch `revert-14548-saeed-nezafat/fix/ssr-scope-cleanup`

</details>

</details>

<!-- finishing_touch_checkbox_end -->

<!-- tips_start -->

---



<sub>Comment `@coderabbitai help` to get the list of available commands and usage tips.</sub>

<!-- tips_end -->

<!-- internal state start -->


<!-- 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 -->

<!-- internal state end -->

- @github-actions[bot] (2026-04-03T02:28:23Z): ## Size Report

### Bundles

| File                       | Size   | Gzip    | Brotli  |
| -------------------------- | ------ | ------- | ------- |
| runtime-dom.global.prod.js | 105 kB | 39.8 kB | 35.8 kB |
| vue.global.prod.js         | 164 kB | 59.8 kB | 53.2 kB |


### Usages

| Name                  | Size    | Gzip    | Brotli  |
| --------------------- | ------- | ------- | ------- |
| createApp (CAPI only) | 48.3 kB | 18.8 kB | 17.2 kB |
| createApp             | 56.5 kB | 21.8 kB | 19.9 kB |
| createSSRApp          | 60.7 kB | 23.6 kB | 21.5 kB |
| defineCustomElement   | 62.6 kB | 23.8 kB | 21.7 kB |
| overall               | 71 kB   | 27.2 kB | 24.7 kB |


<!-- VUE_CORE_SIZE -->
<!-- VUE_CORE_SIZE -->

- @pkg-pr-new[bot] (2026-04-03T02:28:35Z): 
[Open in StackBlitz](https://pkg.pr.new/template/155d0db0-6d7f-4ee3-aec9-457be1f2c68b)


<details><summary><b>@vue/compiler-core</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/compiler-core@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/compiler-core@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/compiler-core@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/compiler-dom</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/compiler-dom@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/compiler-dom@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/compiler-dom@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/compiler-sfc</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/compiler-sfc@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/compiler-sfc@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/compiler-sfc@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/compiler-ssr</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/compiler-ssr@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/compiler-ssr@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/compiler-ssr@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/reactivity</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/reactivity@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/reactivity@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/reactivity@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/runtime-core</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/runtime-core@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/runtime-core@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/runtime-core@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/runtime-dom</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/runtime-dom@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/runtime-dom@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/runtime-dom@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/server-renderer</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/server-renderer@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/server-renderer@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/server-renderer@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/shared</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/shared@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/shared@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/shared@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>vue</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/vue@14674
  ```
  

  ```
  npm i https://pkg.pr.new/vue@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/vue@14674.tgz
  ```
  
</p></details>
      
    

<details><summary><b>@vue/compat</b></summary><p>

  ```
  pnpm add https://pkg.pr.new/@vue/compat@14674
  ```
  

  ```
  npm i https://pkg.pr.new/@vue/compat@14674
  ```
  

  ```
  yarn add https://pkg.pr.new/@vue/compat@14674.tgz
  ```
  
</p></details>
      
    

_commit: <a href="https://github.com/vuejs/core/runs/69798064095"><code>8b04f8a</code></a>_


## Issue #14669: onScopeDispose is triggered on SSR
https://github.com/vuejs/core/issues/14669
state: closed

### Vue version

3.5.31

### Link to minimal reproduction

https://play.vuejs.org/#__SSR__eNp9VE1v00AQ/SvDXnCl1AYVLlVS0UIlyqFUTQUHFlFjT5It611rd51GivLfeWs7rlM+DonjnXk7b968yVac13W6bliciqkvnKoDeQ5NTTo3y5kUwUtxJo2qausCbanx/N7ixec/NdOOFs5WJEWaFcOpFNJIU1jjI6DyS6TNDoHJkTTTrKuH2/ESuKp1HhhvRNPV67NtD91NM7y1p8rUTaD1cWVL1uCGuBSUITjNRngxAWuUX6hl+uCtQWvbiJciclSa3ec6KNCT4pTaSIzlWtvHT+1ZcA1P9ufFiotffzl/8Jt4JsWNY89ujbaHWMjdkkMXvpxf8wa/hyDYN1Gk/wRv2VvdRI5d2kVjStAe5bVsr9qhKLO885ebwMbvm4pEY+auzZcC843a/6v1J7on6ZsWJ80OKj6NFDpCxcEEjhcTsmZe2Jo/KI+kkRVQrHMAb9r0zgiHvplRckSzs46C5kBBVegPIOrz4+xnsVAixUdGt/TVOl2+kALWoWfFk9Ft3QUWnLVdAlx2KT2O6FGZ0j6mhebc3aGqbULSVm/jO3zHp8MOOLO3L+RobcWbHC7jNEQ1sozCSnlyjfGkDF3DldAJ1HDO2CJ4wqWj1Skcw6Dz+S1W7g+5cNuXhl/6Hnfs2JTsMFs6v7kilIlqei4JVmBH94BlB6ns7sfFusM7Ow/tJeNyz3GxfI+LzIaN7v8ZYribSY7o7KCNBJ9WscNyCTKPUqhgklWo9DCb8WRiANAoOJRdq8Bpv7Otuj0h1N8TehdzHnxW62apzHHPbGi45IUy8Fi8YtQuMAduRFre6PY5pCcJ5ozpTUCwqnJTTiD43LuLRukSlhj4713ROakj4k/pG7gkR9/3m9N19AMSx4VELyfp2/Tkldj9Bk0U22Q=

### Steps to reproduce

Create a composable that have onScopeDispose
Execute in SSR

### What is expected?

onScopeDispose isnt triggered, that normal because there is no reactivity in SSR, so no need to trigger cleanup hook.
onScopeDispose never trigger.

### What is actually happening?

onScopeDispose is triggered in 3.5.31
the behaviour changes since this version, it's a breaking change.

### System Info

```shell
System:
    OS: Linux 6.17 Ubuntu 25.10 25.10 (Questing Quokka)
    CPU: (12) x64 AMD Ryzen 5 7500F 6-Core Processor
    Memory: 20.43 GB / 30.43 GB
    Container: Yes
    Shell: 5.2.37 - /bin/bash
  Binaries:
    Node: 24.13.0 - /home/jean-mi/.nvm/versions/node/v24.13.0/bin/node
    npm: 11.6.2 - /home/jean-mi/.nvm/versions/node/v24.13.0/bin/npm
    pnpm: 9.4.0 - /home/jean-mi/.nvm/versions/node/v24.13.0/bin/pnpm
  Browsers:
    Chrome: 145.0.7632.116
    Firefox: 149.0
    Firefox Developer Edition: 149.0
  npmPackages:
    vue: 3.5.31 => 3.5.31
```

### Any additional comments?

The playground contain all files to reproduce, but its not visible on browser.
copy files in your IDE then run vite-node example.ts to really execute.
