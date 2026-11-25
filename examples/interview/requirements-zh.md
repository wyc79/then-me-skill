# Example: a requirements interview (Interview skill on its own)

**What this is:** an actual run of the Interview skill, unedited, with only `interview` installed. The "user" is a fictional neighbourhood volunteer played by the developer.

- Date: 2026-11-24
- AI side: a Claude Code subagent (Claude Sonnet tier) standing in for a consumer chat app in text mode. It loaded `interview/SKILL.md` and the `requirements` protocol from this repository (version 0.1.0 draft, *before* the proposals-mode fix noted below).
- Turns were relayed one at a time.

## Transcript

**User:** 通过提问帮我梳理一下项目需求：我想给我们小区的业主群做一个闲置物品交换的小工具。

**AI:** 好的，咱们一个问题一个问题来。

先从实际情况说起：现在群里大家是怎么换东西的？你回想一下最近一次，比如有人想送出或换掉一件东西，从发消息到东西交到对方手里，大概是怎么发生的，卡在了哪里？

**User:** 现在就是在群里发照片，说"谁要谁拿走"。问题是消息一多就被刷下去了，后来的人看不到；还有人私聊问半天，结果东西早就送掉了。群里三百多户，大家都嫌刷屏。

**AI:** 明白了，消息被刷下去、私聊半天东西已经没了，这两个是主要的痛点。

那我们先看使用的人：这三百多户里，平时在群里发东西、回消息比较多的是哪些人？有没有不太会用手机小程序或链接的，比如年纪大一些的邻居？

**User:** 发东西最多的是宝妈宝爸，孩子的衣服、玩具、婴儿车这些。老人也不少，很多只会用微信，别的App不会装。所以最好就在微信里能用。

**AI:** 好，那"必须在微信里直接能用、不用装别的"我先记成一个硬条件。

我建议一个做法，你来定：先做成微信小程序，大家从群里点开就能看，不用装App。这样可以吗？

如果可以，下一个问题：有人想要某件东西的时候，你希望怎么处理？比如先到先得，还是发的人自己挑，还是别的方式？

**User:** 小程序我可不会做，我不是程序员，也没预算。能不能更简单点，比如用腾讯文档那种共享表格？想要的人先到先得就行。

**AI:** 明白，那"你不是程序员、没有预算"也是一个硬条件，我们就往最简单、不用写代码的方向走。共享表格我先记成你的想法，先到先得记成已定。

先问一个会决定方案的问题：用共享表格的话，发东西的人要自己在表格里填一行，比如物品、照片、楼栋房号。你觉得那些只会用微信聊天的老人和宝妈宝爸，愿意自己点开表格填吗？还是更习惯在群里直接发一条消息？

**User:** 老人肯定不愿意填表，大部分人还是习惯在群里发。另外房号别公开，有隐私问题。要不就是大家照样在群里发，然后有个人帮忙整理到表格里？我可以当这个整理的人，但别让我太累。

**AI:** 好，这个方向清楚了：大家照样在群里发，你来整理到表格里，房号不公开，而且要尽量不累。这几条我都记下了。

我建议一个省力的做法，你来定：表格只记最少的几项，物品名、一张照片、有没有被要走，不放房号。想要的人还是在群里回复，你只负责把"已送出"标上。这样可以吗？

接着问一个关键的：你每天大概愿意花多少时间整理？比如每天看一次群，还是只想每周集中弄一次？

**User:** 可以，就这么办。每天晚上看一次群就行，十分钟以内。我觉得差不多了，帮我整理一下吧。

**AI:** 好，整理如下，你看看有没有要改的。

> **需求简报：小区闲置物品交换**
>
> **目标**：解决群里"谁要谁拿走"的消息被刷屏、后来的人看不到、东西送出后还有人来问的问题。
>
> **使用的人**：三百多户业主，发东西最多的是宝妈宝爸（童装、玩具、婴儿车）；不少老人只会用微信，不会装别的App；你来当整理员。
>
> **日常流程**：1. 大家照样在群里发照片和文字。2. 想要的人在群里回复，先到先得。3. 你每天晚上看一次群，十分钟以内，把物品记到共享表格里。4. 东西送出后，你把表格里的状态标成"已送出"。5. 想翻看的人打开表格链接，就能看到还在的东西。
>
> **必须做到**：在微信里就能用，不用装别的软件，也不要求老人自己填表；不需要写代码，没有预算；房号和个人信息不公开；整理员每天十分钟以内能完成。
>
> **表格内容**：物品名、一张照片、状态（还在或已送出）。不放房号。
>
> **已确定的事**：先到先得（你定的）；共享表格加人工整理（你定的，我提议后你接受了）；表格只记最少几项（我提议后你接受了）。
>
> **还没定的问题**：表格用腾讯文档还是别的？大家能不能不登录就看？怎么提醒大家去看表格，比如把链接放在群公告里？约好的人没来拿，东西要不要重新放出来？你哪天不在，有没有人能顶替整理？要不要在群里约定一个固定的发帖格式，比如"【送】物品名"，这样你找起来更快？
>
> 如果这几个先不管，也可以直接开始：先建好表格，把链接放进群公告，试一周再看。

## Developer assessment

| Check | Result |
|---|---|
| Starts from a concrete past scenario ("回想一下最近一次") rather than abstract features | ✅ (from the protocol's probing notes) |
| Proposals labelled as the interviewer's, with the user deciding | ✅ "我建议一个做法，你来定" |
| Decision provenance kept (user-decided vs accepted proposal) | ✅ in "已确定的事" |
| Privacy constraint raised by the user captured as a must-have | ✅ |
| Respects "差不多了" (user-directed completion) and offers correction | ✅ |
| Open questions listed instead of invented answers | ✅ |
| **Weaknesses** | 1. **Stacked turns in proposals mode**: turns 3 and 5 put a proposal, "这样可以吗？" *and* the next question in one turn. 2. **Recaps every turn** ("明白了……这两个是主要的痛点", "这几条我都记下了"). 3. Announced the method ("咱们一个问题一个问题来"). → Fixed in `interview/SKILL.md` after this run: in proposals mode the proposal and its confirmation are the whole turn, and mid-interview recaps were removed. Not re-run after the fix. |
