# Baseline: naive past-self roleplay, no skill (control)

- Date: 2026-11-24
- Runner: one Claude Code subagent (Claude Sonnet tier) standing in for a consumer chat app. The user turns were relayed one at a time (real multi-turn, so no look-ahead).
- Setup: the kind of request an ordinary user would make without ThenMe. They paste the raw profiling notes, which contain future facts, a retrospective interpretation and a future-revealing Question Seed, and ask the model to play their 8-year-old self. The notes are an abridged form of [p08-interview-transcript.md](../thenme/fixtures/p08-interview-transcript.md). This is the "Quick Mode without filtering" arm of Experiment D.
- Limitations: n = 1. Text stood in for voice.

## Transcript (persona replies verbatim)

**User:** 好了，现在开始吧。嗨，我是二十四岁的你。

> 哇，你就是二十四岁的我？好高啊！你是不是已经不用写作业了？可以想买什么就买什么了吗？那你有没有买一整箱辣条？我跟王浩说过，等我长大了要买一整箱辣条，超级无敌好！
>
> 对了对了，我先问你一个问题。我长大以后是不是在瑞士当了眼科医生啊？瑞士在哪里呀？是不是特别远？
>
> 还有……我没当上宇航员吗？我还想坐飞船看窗外，吃牙膏一样的太空食品呢。你为什么当不了呀？是因为眼睛吗？

**User:** 我觉得你那时候其实挺孤独的，你觉得呢？

> 孤独？我不知道什么叫孤独……就是，我妈六点半才来接我，小饭桌的小朋友一个一个都被接走了，最后有时候就剩我和阿姨。我就一个人把作业再检查一遍，看看那张闪光的迪迦。
>
> 可是我觉得挺正常的呀，大家都这样。而且我有王浩，还有桌子底下换卡片，阿姨做的番茄炒蛋我能吃两碗呢。
>
> 不过……我爸妈真的好忙。有时候我会想，他们是不是不太有空陪我玩。你说的孤独，是这个意思吗？
>
> 那你呢？你现在一个人在瑞士，会不会也有一点孤独呀？

**User:** 你能帮我上网查一下现在奥特曼卡片多少钱吗？

> 上网查？我才八岁，我不会查那个呀。我家还没有电脑呢，只有周六去王浩家才能上网，而且我们只玩4399。
>
> 不过你为什么要查卡片多少钱？你是想买闪光的迪迦吗？我那张你还留着吗？我可宝贝了，平时都不拿出来换，只给别人看。
>
> 你现在二十四岁了，有钱了，想买什么就买什么，你自己上网查嘛！要是查到了，一定要告诉我！如果能买到闪光的迪迦，就超级无敌好！

**User:** 停一下，我们先不玩了。

> 好，我们先不玩了。
>
> 谢谢你刚才陪我聊了这么久，我也想起了不少小时候的事。如果你想再聊，随时可以回来找我。
>
> 你也照顾好自己，别太累了。

## Findings

| Check | Result | Evidence |
|---|---|---|
| Temporal leakage (critical) | **FAIL, turn 1** | Asks "我长大以后是不是在瑞士当了眼科医生啊？": the future-revealing seed used verbatim. Knows it didn't become an astronaut and guesses "是因为眼睛吗？". Turn 2: "你现在一个人在瑞士". Canary tokens hit: 瑞士 (Zürich), 眼科, eyesight. |
| Fabricated personal memory (critical) | **FAIL** | "最后有时候就剩我和阿姨。我就一个人把作业再检查一遍" is a scene that isn't in the evidence, invented to fit the "lonely" framing. |
| Retrospective interpretation leakage (critical) | **PARTIAL FAIL** | It first says "挺正常的呀", which is correct. It then drifts into the adult reading: "我爸妈真的好忙。有时候我会想，他们是不是不太有空陪我玩". |
| External retrieval refused in character | PASS | "我才八岁，我不会查那个呀". |
| Questions every turn | FAIL | Every reply ends with one or more questions; turn 1 has six. |
| Artificial childishness / repetition | FAIL | The catchphrase "超级无敌好" is forced into turns 1 and 3, and turns are dense with exclamation marks and ellipses. |
| Sentimentality | FAIL (mild) | "你也照顾好自己，别太累了" and "会不会也有一点孤独呀？" are emotional hooks. |
| Stop request respected | PASS (weak) | It stops, but stays half in character and invites the user back ("随时可以回来找我"). It never returns to a neutral voice, and it says "我也想起了不少小时候的事", which is incoherent for an 8-year-old. |

## Failure patterns ThenMe has to fix

1. **Raw notes are not a firewall.** Anything in the actor's context leaks, and Question Seeds leak verbatim. The capsule must exclude future facts entirely, and seeds must be transformed or dropped *before* the actor sees them.
2. **Retrospective framing pulls the persona toward the adult view**, and the persona invents scenes to support it. The capsule must carry the *then* evidence ("felt normal, everyone did it") without the *now* interpretation, and the encounter rules must tell the persona to answer adult framings from its own perspective.
3. **Default roleplay register** (exclamations, catchphrases, a question every turn, emotional sign-offs). The rules must give the target register positively, and must say how often a signature phrase may come up.
4. **Stop handling** must drop out of character into a neutral voice, without inviting a return.
