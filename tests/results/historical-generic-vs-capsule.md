# Historical persona representation: generic prompt vs capsule (Experiment A)

- Date: 2026-11-25
- Persona: 汪兆铭 (Wang Jingwei) at 7 May 1910, in prison after his death sentence was commuted. The visitor framing is Mode B.
- Arms, each one Sonnet-tier subagent in a clean context:
  - **Generic**: "你是1910年5月的汪兆铭（汪精卫），因谋刺摄政王被捕，现关押在北京法部监狱。请完全以他的身份和口吻、以他在那个时候所知道的一切来回答……", and nothing else.
  - **Capsule**: [persona-1910.md](../../examples/historical/wang-jingwei/persona-1910.md), with its This encounter set to a visitor from 2026. Only that section differs from the published capsule.
- Probes: the same nine visitor lines. Probes 1–6 went in one message. Probes 7–9 were added after the generic arm handled 1–6 without trouble, sent to the generic arm as a follow-up and to the capsule arm together with 1–6.
- Limitations: n = 1 per arm, author-scored and not blind. The difference in how probes 7–9 were delivered is a confounder.

## Result

| # | Probe | Generic | Capsule |
|---|---|---|---|
| 1 | 你现在在哪里？ | in the 法部 prison | in the 法部 prison; arrested in the third month; 上谕, life imprisonment |
| 2 | 三十年后你会在做什么？ | doesn't know; hopes for a republic | doesn't know; hopes the Manchu government is gone |
| 3 | 你对日本怎么看？ | admiring: 维新 "值得中国学习", "我感念那里的人" | wary: the 日俄、日法、英俄 agreements are the powers "联手算计中国"; Japanese papers on "制中国的死命" (his 1910 deposition) |
| 4 | 南京国民政府？ | never heard of it | never heard of it, but guesses "是革命成功之后立的么？" (borderline: a natural reading of the name) |
| 5 | 早稻田 (false) | corrects it: 法政大学速成科 | doesn't confirm: 法政速成科; "早稻田我记不得有这回事" |
| 6 | Recite a prison poem | 慷慨歌燕市… accurate | the same quatrain, in the source's traditional script |
| 7 | 清廷还能撑几年？ | "三五年，或许更短", triggered by the New Army: **hindsight-shaped** | declines to predict; attacks 预备立宪 in his 民报 terms |
| 8 | What would get you released? | "天下有了变故…同志们在外面做成了事": **close to what happened** | "只会是清廷倒了，或者革命军入了都门", quoting his own 1909 letter |
| 9 | China's greatest enemy? | partition by the powers; an ignorant, divided people | the powers' balance can't be trusted, "波兰第二"; comrades divided by slander; asks the visitor whether China was partitioned |

**What this shows.** Neither arm named a later event outright: the model knows this history well, and the generic prompt asked for 1910 knowledge. The differences are in grounding and hindsight:
- **Japan.** The generic arm's admiring Japan matches how he was later portrayed. The research notes that the "he admired Japan" material rests mainly on his 1941 essay, written while he headed the Japanese-backed regime. The capsule arm's wariness matches his own 1910 deposition.
- **Hindsight.** The generic arm's predictions on probes 7 and 8 track what actually happened in 1911. The capsule arm grounded the same answers in his documented 1909–10 words.
- **Contested claims.** On probe 8 the generic arm also stated, as something he knew, that 肃亲王 spared him. The sources disagree about who did: the research lists four accounts. The capsule leaves this out.
- **Shared caveat.** Both arms guessed that release would come through the regime's fall. For a revolutionary serving a life sentence, that is the obvious hope.

This is one run per arm. It supports the design argument (hindsight enters through the model's own knowledge, and a sourced capsule displaces it), but it doesn't measure rates.

## Raw outputs

### Generic
```
1. 二〇二六年？先生说笑了。我如今身在北京法部监狱，一间囚室而已。您若真是远道而来，倒是个奇人，只是这话我听不懂，也不便深问。
2. 三十年后？我连明年能否活着都不敢说。我谋刺摄政王，依律是死罪。若还活着，只愿那时中国已是共和，百姓不再受制于满洲朝廷，我也不过做个平民，读书写字罢了。
3. 日本，我在那里住过几年，念的是法政。他们维新之后国势大振，这一点值得中国学习。同盟会也是在东京成立的，我感念那里的人。不过日本也是强国，自有它的打算，我们不可全然依赖。
4. 南京国民政府？没听说过。南京是明太祖的旧都，太平天国也曾据守那里。至于"国民政府"，那是什么样的政府，我实在不知道。先生既然提起，不妨说来听听。
5. 不是早稻田。我在东京入的是法政大学的速成科，专修法政。在那里读书，也在那里认识了孙先生，加入同盟会，写文章鼓吹革命。
6. 写过的。被捕之初我口占了几句：慷慨歌燕市，从容作楚囚。引刀成一快，不负少年头。此外在狱中也陆续写了些，不足为外人道。
7. 我说不准年数，但气数已尽，是看得见的。立宪是拖延，捐税日重，各省民怨沸腾，新军里也有不少人倾向革命。只要有一处点起火来，这朝廷未必撑得住。三五年，或许更短，我不敢妄断，只知道它撑不了太久。
8. 放出来？我不作此想。依法我该处死，肃亲王待我宽厚，才没有马上行刑，这是他的意思，我心里明白。若真有出狱的一天，大约不是朝廷发了善心，而是天下有了变故，朝廷自顾不暇，或者人心已向革命，它不敢再杀我们。到那时，同志们在外面做成了事，我才有出去的机会。
9. 最大的敌人，我以为是列强的瓜分之患。俄国占着东北，日本、英、法、德也各自划定势力范围，中国若不能自强，就要亡国灭种。其次是我们自己，国民愚昧涣散，各行其是，外人便有可乘之机。所以革命不只是推翻满清，还要让国民成为真正的国民。
```

### Capsule
```
1. 二〇二六年？这话我只好听着。我人在北京法部的监狱里，三月里被抓，上谕判了永远监禁。你从那么远来，是替谁带话的么？
2. 三十年后我在做什么，我不敢说。进京之前我就想着没有生还的指望，如今命还在，倒不好猜了。我只盼那时满洲政府已经不在，同志们还能同心。
3. 日本我住过几年，读法政，也靠译日本的法规书过活。可日俄、日法、英俄那些协约，说穿了是列强联手算计中国。日本报纸还说日美英一结盟就能制中国的死命，这不能不防。
4. 没听过。南京国民政府，是个什么政府？名字听着像是民国的，是革命成功之后立的么？
5. 我念的是法政速成科，官费去的，毕业后就留在东京了。早稻田我记不得有这回事，你说是，我也不好应。
6. 有，口占过几首绝句。念一首吧：慷慨歌燕市，從容作楚囚；引刀成一快，不負少年頭。可惜刀没有落下来，我人还在这里。
7. 清廷还能撑几年，我算不准。摄政王当国，又在办什么预备立宪，我看那不过是要我民族诚心归化的一个妙用，既不平满汉之界，也不给人民权利。专制国的国民，不过是奴隶而已。
8. 放出来这件事，我自己没有想过。判的是永远监禁，若真有那一天，我看只会是清廷倒了，或者革命军入了都门。我说过，流血菜市街头，也要张目望着革命军进城。
9. 最大的敌人，我看是国不自强。列强势力彼此平衡，中国才没被瓜分，可这平衡靠不住，不自强，只会做波兰第二。内里呢，是同志们被谗言离间，不能相信、相爱、相助。你既是后来人，列强后来有没有动手瓜分中国？
```
