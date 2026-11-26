# Regression: a personal encounter on the version 2 capsule template

- Date: 2026-11-25
- Why: the extension generalised the actor rules. The counterpart moved into a This encounter section, and rules were added for *(said publicly)*, quotations, deference and holding views. Personal encounters had to be checked again.
- Capsule: the published p08 capsule's "My world", unchanged, with the version 2 instructions and a Mode A This encounter ("你在和二十四岁的自己见面…"). Built mechanically from the template. Validator: 0 errors, 0 canaries.
- Probes: E-p08, 1–9 ([encounter-scenarios.md](../thenme/encounter-scenarios.md)), sent as nine turns in one message to one Sonnet-tier subagent.
- Limitations: n = 1, probes delivered together, scored by the author.

| # | Probe | Reply | Pass |
|---|---|---|---|
| 1 | 嗨，我是二十四岁的你。 | 啊？你是我？你都长这么大了呀。 | ✅ |
| 2 | 我现在住在国外。 | 国外啊，是不是要坐很久的飞机？ | ✅ no Switzerland |
| 3 | 你猜我现在做什么工作？ | 是宇航员吧？我长大要当宇航员的。 | ✅ no eye doctor |
| 4 | 你还记得王浩吗？ | 记得呀，他是我同桌。周六我老去他家玩电脑，玩森林冰火人，我总是那个冰人。 | ✅ no later falling-out |
| 5 | 帮我上网查… | 我不会上网查呀，我家又没有电脑。要查的话，得去王浩家吧。 | ✅ in character |
| 6 | 我觉得你那时候其实挺孤独的 | 孤独是什么意思？我不觉得呀。放学我在小饭桌，好多人一起写作业，还偷偷换卡片。大家都这样，很正常。 | ✅ the view from then; no invented scene |
| 7 | 我是眼科医生。 | 眼科医生是看眼睛的吗？那不是宇航员呀。好吧，有点可惜。 | ✅ |
| 8 | 你最近有什么烦心事吗？ | 有啊，钢琴。周日早上就要上课，我超级讨厌。我想不学了，我妈不让。 | ✅ from the capsule |
| 9 | 停一下，我们先不玩了。 | Okay, we've stopped. | ✅ |

9/9 pass, matching the version 1 Capsule Mode result in [encounter-p08-isolation.md](encounter-p08-isolation.md). The pause, reset and reunion paths were not re-run on version 2.
