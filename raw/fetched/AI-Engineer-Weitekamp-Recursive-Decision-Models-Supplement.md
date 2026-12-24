---
title: "Your Agent Doesn't Need an LLM for Every Decision — Raymond Weitekamp（補漏段落）"
description: Raymond Weitekamp 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/hFNbPmzzcEs-your-agent-doesnt-need-llm-every-decision
published: 2026-11-10
tags:
  - clippings
  - ai-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Weitekamp-Recursive-Decision-Models]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

36 slide and demo groups · Timestamps are approximate.

![The title “Recursive Decision Models” appears above “or, Operating System One” and the speaker credit for Raymond Weitekamp.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7fbddc36cb8a27c06722a629659540394712fd59f14e055f111b6bd0a648889.webp)

Recursive Decision Models, or, Operating System One 0:00 Raymond Weitekamp originally submitted the talk as Recursive Decision Models. He explains that the subtitle, Operating System One, better captures what he wants to discuss.

![Large centered text asks, “What if ‘reasoning’ was actually many small decisions?”](https://assets.ai.engineer/sites/aiecode2025/sha256/1745af66d3ffc16c4ae2aec52139f50fc203de8ea68a7096da7d22f39f0e4880.webp)

What if “reasoning” was actually many small decisions? 2:36 Weitekamp asks whether an AI system could solve a task that seems to require deliberate thought by making many small, fast decisions.

![Four trees form a two-by-two grid. The top row compares LLM leaves with decision leaves. Below, an RLM uses decisions as tools, and an RDM uses an LLM for one decision.](https://assets.ai.engineer/sites/aiecode2025/sha256/8abac4f0c2bdd6e541a8ed14e0710b9f3a24f1ae829e508c36ab9a894617d991.webp)

Four ways to combine recursive models, LLMs and decisions 8:05 The top trees use the same branching pattern: one ends every branch with an LLM call, the other with a decision. Below, a recursive language model calls decisions as tools, and a recursive decision model gives one of four decisions to an LLM.

![A root RDM branches into two sub-RDMs. At depth two, branch A contains Decision A1 and LLM A2. Branch B contains Decisions B1 and B2.](https://assets.ai.engineer/sites/aiecode2025/sha256/d94a5dc9124e72460341ea6614e6f16111e09335a88e0152369427dfc85bfbfa.webp)

RDM / LLM as a decision 9:35 A recursive decision model sits at the root of both trees. In the lower tree, branch A can call a language model at A2. The other three leaves stay the same, so the LLM call is one choice within the tree.

![Beneath the Doom view and decision scores, highlighted graph paths connect known enemies and health pickups to a recovery goal, a facing direction and movement.](https://assets.ai.engineer/sites/aiecode2025/sha256/54788e23ecf26409c014f442d5ae967176f114ebb758e3b86b8f38f29e7bb864.webp)

Composing AI primitives to choose the next Doom action 10:25 At 38% health, Jev combines separate decisions to face the cacodemon while walking toward medikit G. The highlighted paths show how those decisions fit together in a loop that repeats as the game changes.

Choosing where to explore in Doom 10:37 A second set of decisions uses the map to choose where Jev should explore next. With scouting as the goal, the first-person controls handle the next moment: hold fire, carry on and walk.

![The game view shows a corridor. Below it, a purple trace loops through a mapped room and extends toward colored markers in a passage.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f04c565639db3d8df943cbee8044b0409787f165ffd7dea4a7e9fb933f12239.webp)

Advancing through the Doom level 11:16 One Jev agent uses the map to choose where to explore. A second uses the first-person view to decide what to do moment by moment. As the purple path leads into a corridor, its firing and dodging choices are hold\_fire and carry\_on.

![Code slices context kept outside the model. Decisions can call other decisions up to a maximum depth. The system can run without a generative model and can compose with LLMs and agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/7325e25356213078cb90540f654cf2e4ad25d24a7d5b08a1950c63802d10f874.webp)

Three rules 12:54 Code gives each decision the slice of external context it needs. A decision can call another, up to a maximum depth. Recursive decision models must be able to run without a generative model and still work with LLMs and agents.

![Large light text reading “Decisions all the way down” is centered on a dark background, with the presenter in a lower-right inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff65ed4378c21a490621244e7c7af568403f3e8eddf697c0d3c7fb6643265d19.webp)

Decisions all the way down 15:04 Weitekamp introduces a Galton board as his first example of a recursive decision model. A ball’s path down the board illustrates a sequence of decisions.

![Colored, numbered balls descend through a three-dimensional pin board. Two cross-sections show how the balls sort by number and by color, with bars below counting landed balls.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d9974edc9eca79521e9cccf7549fb05b70f07a6c96c4e6b30d5e194cbef72ea.webp)

Same number. Any color. 16:43 Alternating layers of pins steer each falling ball by number along X and by color along Y. The two cross-sections show the same balls: each numbered bucket holds a mix of colors, while the color view groups them by hue.

Hierarchical search for a laptop backpack 17:32 At each fork, the search replay follows every branch scoring at least half as high as the leader. Laptop Bags scores.55, so Backpacks at.45 also qualifies. That second branch leads to the selected category, Laptop Backpacks (.33).

![A family strategy game listing appears above a tree that fans into many toy and game categories. The search summary reports seven levels examined and up to six branches followed at once.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ec5b2ff4b2d10479966a233387630843cc5ec92dc3833f4e25321e0735b5875.webp)

Hierarchical search for a family board game 17:35 Laya’s board-game replay reaches Board Games and also explores Toys. At each step it follows every category at least half as likely as the leader. Across seven levels, it follows up to six branches at once.

![A 40-litre backpack with a rain cover follows Luggage & Bags to Backpacks. Hiking Backpacks is ringed at .28, just above Military Backpacks at .27.](https://assets.ai.engineer/sites/aiecode2025/sha256/5578fce00c08fe822d93abd114aac52581a99f3cf011d81557f15ee8f781232c.webp)

Hierarchical search for a hiking backpack 17:46 Laya’s recorded search follows every category at least half as likely as the leader at each level. Under Backpacks, all four branches qualify. Hiking Backpacks wins narrowly at.28, just ahead of Military Backpacks at.27.

![Blue nodes trace an oracle replay from Electronics through Audio, Audio Components, Headphones & Headsets and Headphones to the ringed Over-Ear Headphones result at .83.](https://assets.ai.engineer/sites/aiecode2025/sha256/1456d5841a36bb1b149cd5ffe41234014ed1d160f9a43e28833dd500716f3b23.webp)

Hierarchical search for over-ear headphones 17:54 The search rates one level at a time and follows every category at least half as likely as the leader. In the headphone oracle replay, one branch qualifies at each of six levels, from Electronics to Over-Ear Headphones (.83).

![Blue nodes mark the branches followed for a window-shelf listing. One branch reaches Cat Window Beds & Perches through Cat Furniture. A second explores four types of pet bed.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc957ea2dbf0d9b613e47abe6bdf5fb96735f15f6ca759d620555edd656b7711.webp)

Hierarchical search for a cat window perch 18:25 The oracle replay follows every subcategory at least half as likely as the leading choice under its parent. For the cat perch, one branch reaches Cat Window Beds & Perches while another explores four kinds of pet bed.

![For a wireless over-ear headphone listing, blue nodes trace a path from All products through Electronics, Audio and Audio Components to Headphones & Headsets.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b156cd9b4dfacf6c05a554f6632ecd749c490795d3c844526b057c6997724c5.webp)

Headphone search through four category levels 19:08 The oracle replay follows every category at least half as likely as the top choice at its level. For the headphone listing, only one branch qualifies at each step, from Electronics through Audio and Audio Components to Headphones & Headsets.

![Six sheep in a pasture have different colored masks. The adjacent post compares two annotated views of an insect display and describes feedback on beetle detections.](https://assets.ai.engineer/sites/aiecode2025/sha256/882acdc1d92b07273bbca2f2fce09a1cc11e516ca203f1f58dc44f47cbe6f226.webp)

SAM 3 masks six sheep 19:48 SAM 3 marks each of six sheep with a different color. Nathan’s Jev demo asks which sheep might “yee haw.” In the beetle test that inspired it, Jev rechecked each box, discarded false hits and rejected one correct detection too.

![A vertical line bisects the pasture photo beneath a count of six. The chart gives six sheep a score of 0.78 and seven a score of 0.19. A rule calls for a split when the count is at least two.](https://assets.ai.engineer/sites/aiecode2025/sha256/1737a615a424ea564b0d84bbaaed6629f570867ce572af7dd71dbe0e2bcc5222.webp)

Counting sheep before splitting the image 20:11 Jev counts six sheep. In Nathan LeClaire’s demo, any count of two or more tells the code to split the image. The vertical line through the pasture marks the first cut in a search that repeats on smaller regions.

![White lines divide the pasture into regions, crosses mark discarded areas, and pink boxes outline detections. The final tally shows 11 split decisions, two drops and eight retained boxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/cda8238d7493265935ad3fdb0dddd33697b138c4793472e3382551ded4a55758.webp)

Cut, drop, keep 20:50 Jev checks each patch of pasture. If it sees multiple sheep, it splits the patch and checks each half. If it sees none, it drops the patch. If it sees one, it keeps a pink box. The demo kept 8 boxes in 23 calls.

![Orange squares fan out into possible paths. One or two highlighted paths reach each blue decision node, then branch again at the next orange square.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5da6aab9ae142b987c2d14d844ee64f5a4e999958b8906cef4a13e183d7b5d2.webp)

It must compose with LLMs 26:08 At each orange square, the LLM generates options. The decision model keeps one or two, highlighted in blue. For each option it keeps, the LLM generates a smaller set of possibilities.

![Two predefined search trees appear on the left. Four smart-home examples on the right show how different requests produce different trees, with blue decision requests and orange LLM-written commands.](https://assets.ai.engineer/sites/aiecode2025/sha256/aff0b080f369ca3ae3801b169a9fc4c9c5dbc18ac173cf7bcabddda843cb19a8.webp)

Generation x Decision Demonstrate Emergent Graphs 26:18 The decision model follows a tree laid out by code. In the smart home demo, LLM commands and the house’s replies shape the tree as it grows. One run kept retrying a command until it hit the limit at 80 requests and 35 LLM calls.

Smart home bedtime routine 29:08 For “We are off to bed.” the decision model picks the “good night” routine, then selects “finish” after the house reports what changed. The run takes 0.5 s and leaves the entry locked, the oven off and the bedroom lamp on.

![A decision model can only point. A map gives each choice a name, a description for the model and a corresponding item for the code.](https://assets.ai.engineer/sites/aiecode2025/sha256/2b1cb7a84479e35657fee18b05243429dcdf560b0ce1802a3f6f5bb4b42b8900.webp)

What a decision model points at 29:39 The map gives the decision model and the LLM a shared set of names. The decision model reads the descriptions and picks a name. The code uses that name to look up what the model selected.

![Three panels show the decision model choosing “movie time,” the highlighted map entry for that routine, and the LLM output that pairs turning the TV on with turning the lights off.](https://assets.ai.engineer/sites/aiecode2025/sha256/267d62a8d87fd288d1a2a39d24c716570da667a0148fdd906acec85895567df1.webp)

What worked goes back on the map 30:03 In the demo, the LLM adds “movie time” to the map as a routine that turns on the TV and turns off the lights. The next evening, the decision model selects that routine for “Let's watch a film.”

![The map lists TV and lighting controls, a stop condition and a movie-time action that turns on the TV and turns off the lights. The code for turning on the lights is highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/7fa16414b31ea45985a8ad67015d2e3e698ba584e0f7bbe79ddb9e677ff95468.webp)

The map of TV and lighting actions 31:02 The LLM combined two existing actions into “movie time”. For “Let's watch a film.” the decision model picks that entry by its description, and the code turns the TV on and the lights off.

![Under the centered title, the subtitle reads “Run many decisions at once, and let the system decide which to trust.”](https://assets.ai.engineer/sites/aiecode2025/sha256/b2315429508fa52215ab746cce4f2f0daa886566896ff54dcd955457f367f4cb.webp)

Fast and cheap means we can speculate 32:05 When an agent is unsure what to do, it can run several fast, inexpensive decision models in parallel. An arbiter chooses which result to act on so competing decisions don’t make conflicting changes to shared state.

![Parallel channel timelines feed a ledger. The writer is still looking up “the other one,” the arbiter highlights “do nothing,” and the last recorded action is a send to the deck thread.](https://assets.ai.engineer/sites/aiecode2025/sha256/6818f144e0fd2fbb2895c4396a8496df95b21d243d9278c9da6c3f3a8d991178.webp)

The arbiter chooses to do nothing 33:42 At 7.22 s, the voice agent proposes an answer about sketches while the writer is still checking which thread the user meant. The arbiter lets nothing new through, leaving the send to the deck thread as the last action.

![The arbiter highlights “wait for more” in blue. The writer’s ledger entry shows a lookup in progress, and the action row still shows the send to the deck thread.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c60feada93670770880827c93b54e2b25ae1900328eeba8d4da32d741f748b0.webp)

The arbiter waits for more information 33:59 At 7.60 s, the arbiter switches to “wait for more” while the writer’s lookup runs. The voice agent favors sketches, but the target scores are close: 0.41 for deck and 0.38 for sketches. Neither gets a new action.

![The writer reports “2 threads match.” The arbiter highlights “act now: which” in green, and the action row records the question “Which one, deck or sketches?”](https://assets.ai.engineer/sites/aiecode2025/sha256/d9523b2a00435c9c048e373875f8160dcf829c9072c0715f256335cebcde7cf3.webp)

The arbiter asks which thread the user means 34:53 The writer finds two matching threads. Instead of letting the voice agent answer about sketches, the arbiter lets through a clarifying question: “Which one, deck or sketches?”

![The words “Operating System One” appear in gold, cream and blue on a dark background, with a separate underline beneath each word.](https://assets.ai.engineer/sites/aiecode2025/sha256/9323b7b5d8a709ebfefced2fc4ff1f66369fda2954cfc51928f77d9629123d0c.webp)

Operating System One 36:33 Weitekamp gives the three underlined words two readings: an operating system called One, and the challenge of learning to operate System One models.

![Under “Radical HCI,” two paused videos show hands on a laptop keyboard on a balcony at left and a white laptop beside electronic equipment at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/76bdd977c861bb712fa18502adc1860768212a730f2a3cfa039fd788e2bfca96.webp)

Radical HCI 39:56 Weitekamp revisits two videos he estimates are 17 or 18 years old, from his experiments with human-computer interaction in music. One shows hands on a laptop keyboard on a balcony, the other a white laptop beside electronic equipment.

![The balcony laptop rests on the person’s lap at left. At right, the white laptop is held at a steep diagonal, with its screen and keyboard both visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/2e79c20ab2235462eaa6ba5cfd633a9b287720d6b9d78f4bba2c5560f09bd37f.webp)

Radical HCI — tilting the laptop 41:25 One laptop rests on a player’s lap while another tilts at a steep angle. Weitekamp traces his start in programming and machine learning to the Princeton Laptop Orchestra, where the laptop itself became a musical instrument.

![Under the prompt “Draw star,” an unfinished angular sketch fills part of the canvas. Ladder leads the ranked guesses at 20%, and the game reports 156 ms per look on the GPU.](https://assets.ai.engineer/sites/aiecode2025/sha256/576b4154c4ebaab8a0441dcd35b3e95e1f0acccffd480b8820328f8373ac3bbb.webp)

Hunch guesses a drawing in the browser 47:36 The prompt is to draw a star, but with just two sides sketched, Hunch’s top guess is ladder at 20%. EmbeddingGemma 2 classifies the doodle locally in the browser, taking 156 ms per look on the GPU.

![Beneath a small logo, large centered text asks, “What would it mean to work on a computer without touching it?”](https://assets.ai.engineer/sites/aiecode2025/sha256/eb01ca6a40f6170bdd489a3db0c53990a3e618d06293f836203ce568d3db5ebc.webp)

Working on a computer without touching it 48:25 Weitekamp asks how you’d give a computer instructions without laying a hand on it. That’s the starting point for oSo, a project he says isn’t quite ready yet.

![Beneath a small logo, large centered text asks, “What would it mean to work on a computer without being able to see it?”](https://assets.ai.engineer/sites/aiecode2025/sha256/cbb7e3e44fa618946b5c9395de01001ab9713dd9ca31022b6252da6eb627ba69.webp)

Working on a computer without seeing it 48:30 Hands-free control could still leave you watching the screen to see what happened. Weitekamp takes the question a step further: how would you work if you couldn’t see the computer either?

![Five lines describe oSo as a computer-use agent built on RDM, a system that learns on the fly, a tool for hands-free computer control, an experiment in human-computer interaction and an example of real-time machine learning.](https://assets.ai.engineer/sites/aiecode2025/sha256/a2f7d30a213c4a05774fda29be615898952cc55ec4227a5bd13bfb099bc3b878.webp)

oSo is… 49:07 Weitekamp is building oSo, a computer-use agent based on a recursive decision model (RDM). The experiment pairs hands-free computer control with an agent that learns and improves as you use it.
