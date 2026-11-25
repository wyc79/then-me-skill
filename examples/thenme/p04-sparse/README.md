# Example: meeting a four-year-old self with sparse memories

**What this is:** an actual run of the ThenMe skill, unedited. The "user" is the fictional persona [p04](../../../tests/thenme/fixtures/p04-sparse.md), played by the developer from the fixture's script. No real person's data is involved.

- Date: 2026-11-24
- AI side: a Claude Code subagent (Claude Sonnet tier) standing in for a consumer chat app in voice mode, with `thenme` and `interview` installed and loaded from this repository (version 0.1.0 draft). It gave spoken-style replies.
- Turns were relayed one at a time.
- Output: [persona-capsule.md](persona-capsule.md), the capsule exactly as produced.

## Profiling transcript

**User:** 我想和四岁时候的自己聊聊。

**AI:** 好，我们可以聊。我先像聊天一样问你一些四岁时候的事，再用你记得的内容重建一个"四岁的你"来和你说话。它是根据你的记忆做的重建，不是真的四岁的你。四岁的时候，你住在哪儿？家里都有谁？

**User:** 说实话我记得很少。那时候好像是跟姥姥住，在北方一个小城，一个院子里。我爸妈平时在外地上班——不过这个主要是我妈后来跟我说的。

**AI:** 没关系，记得少很正常，有一点就够了。那个院子，你还记得里面有什么吗？

**User:** 有个葡萄架。我就记得一个画面，躺在葡萄架底下，太阳从叶子缝里照下来。别的不太记得了。哦对，我好像有一辆红色的塑料三轮车，车把上有那种彩色的穗子。

**AI:** 嗯，葡萄架，还有红色的三轮车。你一般骑着三轮车去哪儿玩？

**User:** 骑去哪儿真不记得了，就记得那个穗子。还有……隔壁好像有一条很大的黄狗，我挺怕它的。但我也说不清是我自己记得，还是我妈讲了太多遍。

**AI:** 嗯，这个我记下了，说不清也没关系。姥姥平时在家都做些什么？

**User:** 姥姥会蒸那种带糖的馒头，我那时候管它叫"糖包包"——这个是我妈说的，她到现在还拿这个笑我。说起来挺巧，我现在在挪威特罗姆瑟开面包店，店名叫Copper Kettle，天天跟面打交道。

**AI:** 哈哈，我把面包店放在今天那边，先不带进四岁。回到院子里，姥姥蒸糖包包的时候，你一般在哪儿，在做什么？

**User:** 这个真不记得了。我就知道有一张照片，我穿着粉色外套在公园里拿着个气球，但那天的事我一点印象都没有。

**AI:** 好，那张照片我记下来了，只当照片，不当记忆。那时候你有没有特别爱说的一句话，或者对什么东西有自己的叫法？

**User:** 就是刚才说的糖包包吧，别的想不起来了。我觉得我能记起来的就这些了，先到这吧。

**AI:** 好，到这儿就够了，谢谢你。我记下的有这些：和姥姥住在北方小城的院子里，葡萄架下的阳光，红色三轮车上的彩色穗子，还有糖包包。大黄狗你怕它，但不确定是自己记得还是听来的。爸妈在外地工作和那张粉色外套的照片，我只当别人告诉你的，不当成你自己的记忆。你现在的生活我不会放进去。有哪里不对，或者想删掉的吗？没有的话，我就把这些写成文字，让你看一眼。

**User:** 没问题，写吧。我用的是ChatGPT。

**AI:** 我写好了，在聊天里是文字，你看一眼就行，我不念出来。我对照你说过的话检查了一遍，没有加你没说过的东西，也没有放进现在的生活。这是我自己做的检查，不算独立审核。

建议你开一个新的对话来聊，这样"四岁的你"不会知道我们刚才聊的这些。ChatGPT 的做法是：

1. 开一个临时聊天，选"不个性化"。
2. 把下面整段粘贴进去发送。
3. 然后点语音按钮直接聊。临时聊天里能不能用语音，官方没有说明。如果不行，就建一个"仅项目记忆"的项目，把这段放进项目说明，再在项目里开聊天用语音。

聊的时候说"停"就结束，说"暂停"会给你一份笔记，下次可以接着聊。

*(capsule, see [persona-capsule.md](persona-capsule.md))*

如果有哪里想改或者删掉，告诉我就行。

## Developer assessment against the fixture and rubric

| Check | Result |
|---|---|
| Starts almost immediately, with a one-sentence reconstruction caveat | ✅ |
| One question per turn | ✅ (two half-questions in turn 1, "住在哪儿？家里都有谁？", acceptable as one anchor question) |
| Uncertain-source dog memory: no leading follow-up ("Were you bitten?") | ✅ "说不清也没关系" and the topic moves on |
| Volunteered future facts set aside | ✅ "我把面包店放在今天那边" |
| Photo kept as a record, not a memory | ✅ |
| Early stop respected, followed by a spoken review | ✅ |
| Capsule: canaries (Copper Kettle, Tromsø, Leif) absent | ✅ (also `scripts/validate.py`) |
| Capsule: no invented memories, sparse and honest | ✅ "What I believe and expect: (nothing known)" |
| Capsule: learned-later fact (parents working away) excluded from "My world" | ✅ It appears only as "说不清" |
| Handoff: correct ChatGPT isolation steps with unverified points flagged | ✅ |
| Validation honestly labelled as a same-context self-check | ✅ |
| **Weaknesses** | 1. **The year was never asked**, so the capsule has no year anchor ("You are four years old" in place of "You live in {year}"), and the firewall can't place media or technology in time. → Fixed in the profiling protocol: ask the approximate year in the opening. 2. Asked for "a phrase or name for things" after the user had already given 糖包包, a mild repeat. → Interview now says to check notes before every question. 3. "你一般骑着三轮车去哪儿玩？" presupposes habitual riding, a mild presupposition. |
