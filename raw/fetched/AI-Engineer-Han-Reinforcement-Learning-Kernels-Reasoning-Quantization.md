---
title: "Advanced: Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han"
description: Daniel Han 的工作坊串起監督式微調、可驗證獎勵、GRPO、取樣、選擇性量化與編譯最佳化，強調獎勵設計與效率
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/OkEGJ5G3foU-rl-quantization-agents
published: 2025-07-20
tags:
  - model-training
---

> [影片](https://www.youtube.com/watch?v=OkEGJ5G3foU)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，重點條列、第 01 節、第 02 節、第 03 節、第 04 節、第 05 節、第 06 節與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/81/81f0f5f8003abe6bca23d0a92aa2559d65a99b9046b4066e2639c7e202a873fc.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/OkEGJ5G3foU/hqdefault.jpg)

## Slide chapters

141 slide and demo groups · Timestamps are approximate.

![Unsloth title slide naming Daniel Han as co-founder, with a mascot and a QR code for the slides.](https://assets.ai.engineer/sites/aiecode2025/sha256/e70cf200a28139a174b1dc8ec7a1833578c401e5c890f757640d7ef60ff4a8bc.webp)

Deep-Dive: RL, Kernels, Agents & Quantization 0:26 Unsloth co-founder Daniel Han introduces a deep dive into RL, kernels, agents and quantization. A QR code provides access to the slides.

![Callouts describe a gradient accumulation bug fix, async offloaded gradient checkpointing, and work fixing open-source model bugs, over screenshots and charts.](https://assets.ai.engineer/sites/aiecode2025/sha256/3f8cc163c0fc9f5a3e9399b37b9dfb2e57ab8958716d229e737485a45d6b4e97.webp)

Gradient fixes and checkpointing 0:41 Accumulating gradients over 16 single-example batches produced higher training loss than processing all 16 examples at once. Unsloth traced the discrepancy to loss normalization. After the fix, the loss curves overlap.

![Slide highlights Phi bug fixes, Llama 4 and llama.cpp contributions, and work with Qwen and Mistral, alongside weblog and pull request screenshots.](https://assets.ai.engineer/sites/aiecode2025/sha256/e25c4555e6ad4b9d39a057cd1983c327621e8ca835bb7dde2087127668347ad2.webp)

Open-source contributions 1:23 Unsloth highlights Phi bug fixes merged by Microsoft and Llama 4 fixes in llama.cpp, alongside work with Qwen on Qwen3 and Mistral on Devstral.

![Slide reports over 10 million monthly Hugging Face downloads and 40,000 GitHub stars, with logos and an illustrated mascot.](https://assets.ai.engineer/sites/aiecode2025/sha256/36f192db54734f54015f685a5826427768378d418240c6635ad8227f5a82e67e.webp)

Unsloth usage milestones 1:46 Unsloth had just passed 10 million monthly downloads on Hugging Face and reached 40,000 GitHub stars. Han introduces the package’s main purpose here, making fine-tuning faster while using less memory.

![Unsloth repository page showing files, repository statistics, and a description of its fine-tuning tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca860ee4ce31b48b7732806201bea2a80b64e046ddcaed60478c65f9e927169d.webp)

Unsloth GitHub repository 1:59 Unsloth’s GitHub page advertises 2x faster fine-tuning with 70% less memory. Han points viewers further down the page for free Colab and Kaggle notebooks covering reasoning, continued pre-training and supervised fine-tuning.

![Unsloth Hugging Face profile with collections for DeepSeek, Qwen3, Llama 4, and quantized models.](https://assets.ai.engineer/sites/aiecode2025/sha256/005d2f59525bdfbbbeed54a3a28a9331b67e3b83c0e33a537b5d721d2a28076f.webp)

Unsloth on Hugging Face 2:35 Unsloth uploads quantized models, including DeepSeek-R1-0528, to Hugging Face. Han says small 1.58-bit versions can run on low-VRAM devices and recommends downloading the latest models for fixes.

![LLaMA paper title and authors above a table comparing model sizes and training configurations.](https://assets.ai.engineer/sites/aiecode2025/sha256/2116cd0672ebdc6b21f331d2fed0bfea546228997620e957eef7e20d5931c9dc.webp)

LLaMA paper and model sizes 3:21 The original LLaMA paper compares four models from 6.7B to 65.2B parameters. The two smaller models trained on 1 trillion tokens each, the two larger ones on 1.4 trillion each. All four used the same 4M batch size.

![Training loss falls as token count increases for LLaMA 7B, 13B, 33B, and 65B models.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee6ab146b4c048d76427947e8e3926a65531aaa9684cfc78354a64934d6ce809.webp)

LLaMA training loss 3:53 Training loss drops sharply at first, then falls more slowly as LLaMA sees more tokens. Larger models generally have lower loss at the same token count, though the 65B curve briefly spikes above the 7B curve near 90 billion tokens.

![Gemma 3 model listings beside 14 trillion tokens and Llama 4 Scout listings beside 30 trillion tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/861968c201b49a541defa22d50dc52e86ffd446f8cefd3ba9b54eace30cd7f1b.webp)

Gemma 3 and Llama 4 training tokens 4:41 Han puts Gemma 3 27B’s training data at 14 trillion tokens and Llama 4 Scout’s at 30 trillion. That’s more than twice as many tokens for Scout, with both its base and instruction-tuned versions shown.

![A QR code and Unsloth documentation link for accessing the slides.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f19d1a51e2f6f4bb7e2a0ffafa3089a62858904a9843d04dd22416497ea4210.webp)

Access the slides 5:01 Scan the QR code or use the Unsloth documentation address below it to access the talk slides. Han pauses here for audience questions.

![MMLU scores over time compare closed-source and open-weight models, with their leading scores converging by mid-2024.](https://assets.ai.engineer/sites/aiecode2025/sha256/97d1fc3ec750c24dfab1f2459b41d6adb479419fc2d992b75032bb6b2a7fe814.webp)

Closed-source vs. open-weight models 5:43 On Maxime Labonne’s five-shot MMLU chart, the leading open-weight scores climb faster than the closed-source scores. By July 2024, Llama 3.1 405B was roughly level with GPT-4o, though Claude 3.5 Sonnet still scored higher.

![Conceptual curves mark ChatGPT in December 2022, o1-preview in September 2024, DeepSeek R1 in January 2025, and the labeled SFT, RLHF and RL jumps.](https://assets.ai.engineer/sites/aiecode2025/sha256/b76de2ac9f1eb64155fdc8b1742a83d0270e54d09c12662964a02107b1293b83.webp)

Capability jumps and the open-source drought 7:41 Han’s sketch credits supervised fine-tuning and RLHF with the first capability jump around ChatGPT. He calls the four months between o1-preview’s reinforcement learning jump in September 2024 and DeepSeek R1’s in January 2025 the “OSS drought”.

![A cake, icing and cherry illustrate unsupervised, supervised and reinforcement learning and their relative information per sample.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d4d6c46ae2625001cb8d973e87690c14107ebf3d1560a97836c6946c52a543d.webp)

How much information does the machine need to predict? 9:39 Yann LeCun’s cake analogy compares how much information a model predicts. Unsupervised learning supplies the cake at millions of bits per sample, supervised learning adds 10–10,000 bits of icing per sample, and reinforcement learning adds a cherry of a few bits on some samples.

![A historical slide compares reinforcement, supervised and self-supervised learning using a cake analogy; the surrounding caption dates the talk to September 2016.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9b41ceb76b64d818c99714665e684adcd59792ead97b5b96014f36eda910d8c.webp)

An earlier cake analogy for learning 10:25 Han traces Yann LeCun’s cake analogy to a September 2016 talk. The inset carries a 2019 conference footer and calls the cake self-supervised learning. Human-supplied labels form the icing, and an occasional reward is the cherry.

![An arrow connects a base model to a chat model, with GPT, Claude and Gemini examples on each side.](https://assets.ai.engineer/sites/aiecode2025/sha256/855b3b7561c661a4173ff6fc4a658ec6478f850af35eb2c6e8773ebce3fbf93c.webp)

Training stages: base to chat 10:55 The arrow from a base model to its chat counterpart represents fine-tuning. Han uses GPT, Claude and Gemini to ask what happens along that arrow. How much comes from supervised fine-tuning, reinforcement learning or other methods?

![Base models point to their chat or instruction-tuned counterparts, with examples from Gemma, Llama, Qwen, and Mistral.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5928ec1ff9a348ea955c8b6ad0244f16ef00b5fb8ea5e26bd6291a76ac741de.webp)

Training stages: base and chat models 11:56 Model families label the same transition differently. Gemma 3 goes from PT (pretrained) to IT (instruction-tuned). Llama uses Instruct or Chat, while Qwen 3 drops the Base suffix to name its chat model.

![A training pipeline shows pretraining, supervised fine-tuning, preference fine-tuning, and reinforcement fine-tuning.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8d18db1827e0ba6238f925d15d0a9243d548e0847ab2d8138117f9f5065a257.webp)

Finetuning everywhere 12:46 Han expands the three-stage training pipeline by inserting mid-training before supervised fine-tuning and splitting post-training into preference fine-tuning (DPO or RLHF) and reinforcement learning with verifiable rewards (RLVR).

![A winding black path leads from random initialization to a green final-model point.](https://assets.ai.engineer/sites/aiecode2025/sha256/afbb096b12f9428c43a5cb31418ef8df62050022e7c4a51c76dcb51873788d3d.webp)

From random initialization to a final model 14:28 The winding black line sketches how a model’s weights change during training. Starting with random numbers, the model moves through a high-dimensional space of possible weights toward the green dot representing the final model.

![A path moves from random initialization through pretraining, supervised or instruction fine-tuning, preference fine-tuning, and RLVR.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f1a988b69b407bc9407fc258e681eb3b7383df73d1857d4e37b1a652a6d7468.webp)

A staged path through model training 14:59 Pretraining takes the longest path from random weights to the dark blue point. Han draws supervised or instruction fine-tuning as a short step because it uses less data. Preference fine-tuning follows, then reinforcement learning with verifiable rewards.

![The staged training diagram adds a red path from pretraining to the final point, bypassing supervised and preference fine-tuning.](https://assets.ai.engineer/sites/aiecode2025/sha256/276fc3e0bb7a41e30f1899632bfd25271f5fc25182c62efe443ac6cf4de02a39.webp)

Bypassing fine-tuning stages 15:49 The red path goes straight from a pretrained model to reinforcement learning with verifiable rewards, skipping supervised and preference fine-tuning. Han cites DeepSeek-R1-Zero as an example but favors keeping both stages to avoid wasting resources.

![An agent and target environment exchange actions, states, and rewards; notation identifies the policy.](https://assets.ai.engineer/sites/aiecode2025/sha256/3b0f64692fd0eccb1a298ad50e79199cb2f234a5404d81776aee03e0c612af1f.webp)

Agents in the old sense 16:50 An agent uses its policy to choose an action based on the current state. The environment returns a new state and a reward. The agent’s goal is to maximize reward over repeated interactions.

![Pac-Man maze annotated with actions, positive rewards, negative rewards, and the environment.](https://assets.ai.engineer/sites/aiecode2025/sha256/cfc2661474d55c25970649f9f73a4d288d249c21bb853dd91175d7b69bc9064b.webp)

Pac-Man as a reinforcement learning example 18:00 The maze is the environment. Pac-Man can move up, down, left or right. Each direction is an action, and the dots and ghosts show where those actions can lead to positive or negative rewards.

![Pac-Man maze annotated with actions, positive rewards, negative rewards, and the environment.](https://assets.ai.engineer/sites/aiecode2025/sha256/ebcc61f4e20b1d78aad0ceef27cc03125b6c4f9cf3f629d10e9bf54b693eee17.webp)

Pac-Man reinforcement learning example 18:11 How should Pac-Man move to maximize reward? Eating a dot earns a positive reward, a bigger dot earns a larger one, and running into a ghost incurs a penalty. The agent has to weigh those outcomes when choosing a direction.

![Diagram connecting an LLM agent, inference completion, verifier reward, and next prompt, with the next-prompt connection crossed out.](https://assets.ai.engineer/sites/aiecode2025/sha256/e126efc2aba73d915b011fe603c343b759bcadebc68b338c31845a496c15529c.webp)

Reinforcement Learning for LLMs 18:38 In Han’s example, the LLM’s action is a completion, and a verifier scores it. He crosses out the next-prompt arrow because each question can stand alone. The previous answer doesn’t determine the next prompt.

![The question 2+2 appears beside possible answers, with 4 circled and marked with a positive reward.](https://assets.ai.engineer/sites/aiecode2025/sha256/eada202b7cfe1cbbc53237c64d88f17bed016b6ca0029e869e745bb43d8c9351.webp)

Possible answers to a prompt 19:19 The prompt asks what 2+2 equals. Among the possible answers are numbers, letters and even infinity. Han circles 4 and assigns it a reward of +1, showing how a reward function can score a model’s answer.

![The 2+2 example illustrates increasing the desired answer and reducing undesirable answers, with colored circles and arrows.](https://assets.ai.engineer/sites/aiecode2025/sha256/51d27fd0651a1f6c8f997c31a9e193804bf9b540fe765615a644386989801c90.webp)

Goal of reinforcement learning 21:40 For 2+2, Han wants the model to produce 4 more often and 3 less often. The double downward arrows beside D and B show that he would penalize those answers much more heavily.

![Training data supplies prompts to an agent, whose completions go to a reward model; the reward supports a policy update.](https://assets.ai.engineer/sites/aiecode2025/sha256/85f3f0cd71385569777a6548f5304c1fa2771588bfe94b814631c05021759fad.webp)

RLHF 22:34 Training data supplies a prompt, the language model generates a completion, and a reward model scores it. The reward guides an update to the language model’s policy. Training repeats this cycle across prompts.

![Diagram showing training prompts, generating and reference policies, a reward model, and a policy update.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3c319c085366025e7b4fc72afc085bb9cf37f8bede668923cfbe2e7343afa94.webp)

GRPO policy diagram 23:12 GRPO keeps the generating policy and reference policy inside the agent, while a separate reward model scores completions. Han highlights the main difference from PPO here: removing the value model saves parameters and compute.

![Policy diagram with a binary ground-truth reward and a list of evaluation methods.](https://assets.ai.engineer/sites/aiecode2025/sha256/cfa7e4eb5308eb1fd6bce0018f3aa30dfb0807a8f600aab77c6d36da571c6421.webp)

Ground-truth rewards 48:42 The agent generates a completion for each prompt. A judge, regex, format check or executable code can score it. The agent uses the resulting reward, 1 for correct or 0 otherwise, to update its policy.

![Pac-Man maze annotated with possible actions, positive and negative rewards, and the statement that the best action is unknown.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0c9f304d5fdd312fb91c5f5a3b7dfa834014c90101a163c9f729d7d0e3332da.webp)

Actions and rewards in Pac-Man 50:24 Pac-Man can move in four directions, but which move is best? The maze marks pellets with positive rewards and ghosts with negative ones. Han explains that the outcome of a sequence of moves may only become clear at the end of the game.

![Policy gradient equation annotated with policy, action given state, reward, and gradient labels.](https://assets.ai.engineer/sites/aiecode2025/sha256/8641cf1e166f1fa2c580cb38c7ad3c67b11367d6147d3133547b143f76ac6014.webp)

Policy gradient equation 51:29 The policy gradient weights each action’s log-probability gradient by its reward, sums across time steps and takes the expectation over trajectories. Han corrects the slide’s “Total Gradient” label in speech. J is the objective to maximize.

![Derivative of the log probability of an action given a state, multiplied by reward.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1f6d75531616305a857b58c012cd581605528f3f7ee921de118cb4c6cb28d9c.webp)

Reward-weighted log probability gradient 51:54 For one action in a given state, calculate how its log probability changes with the model weights W. Multiply that gradient by the reward to determine how much the action contributes to the policy update.

![Pac-Man with arrows in four directions, two gray dots, and a red ghost.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb27789b4c4d09bbc9e59b3bf363e53c1c088113cc4def26167c9ffc7a4a6411.webp)

Pac-Man action choices 52:05 Pac-Man has four possible moves. Left and down lead to gray dots to eat, right leads to the red ghost to avoid, and up leads to empty space.

![Pac-Man action choices labeled with rewards: zero up, plus one left and down, and minus ten right.](https://assets.ai.engineer/sites/aiecode2025/sha256/beb7ef702e07d6e638d32064921fc50003f455e5688fba19f600effe74323bab.webp)

Rewards for each action 52:25 Han assigns illustrative rewards to the four moves. Eating a dot by going left or down earns +1, moving up earns 0, and moving right into the ghost costs 10.

![Pac-Man action choices with rewards and a probability of 0.25 for each direction.](https://assets.ai.engineer/sites/aiecode2025/sha256/791ef02453c3f0549c68446104a7bdaa15b5b9f2172fb5ffa213f24921ef0fa1.webp)

Initial action probabilities 52:41 Han starts with a policy that gives each direction a 25% chance. Pac-Man is just as likely to walk into the ghost for −10 as to collect a dot for +1 by moving left or down individually.

![Pac-Man example indicating higher probabilities for left and down and a lower probability for right.](https://assets.ai.engineer/sites/aiecode2025/sha256/de691913b12d76053f2d8d21eb63b87230297bfe805634344248c98c1197dff7.webp)

Favor rewarded actions 53:04 Starting from 25% per move, the policy should favor left and down, which each earn +1, and sharply reduce the chance of moving right into the ghost for −10. The arrows show the intended changes, with no new probabilities specified.

![REINFORCE policy-gradient equations show advantage as return minus a baseline.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a6a3acad71335ed8a2e77993ffdd13d993d61b66fb18e27dff397a1242a0f81.webp)

REINFORCE and advantage 56:27 REINFORCE weights each action’s policy gradient by its advantage. The two equations show how to calculate that advantage by subtracting the baseline reward b from the return G\_t.

![A policy-gradient equation and text describe estimating average reward from the current state.](https://assets.ai.engineer/sites/aiecode2025/sha256/272abf157e9767aa878be63cc09d988e8f2fe690768a6328574fd674475edd03.webp)

Value function and baseline 57:19 The value model estimates the average reward from the current state alone, without seeing the next action. That estimate supplies the baseline b that REINFORCE subtracts from the return.

![A policy-gradient equation accompanies statements that negative advantage is worse than average and positive advantage is better.](https://assets.ai.engineer/sites/aiecode2025/sha256/a60e3b95c5c7bf0816a52468a273cbbbb9db6a9173f37366b66968d6f27d0ab4.webp)

Interpreting advantage 1:08:02 The sign of the advantage tells you how an action performed against the baseline. A negative value means worse than average. A positive value means better than average, so the goal is to take that action more often.

![The PPO objective uses a policy probability ratio and a clipped ratio weighted by advantage.](https://assets.ai.engineer/sites/aiecode2025/sha256/18247ef0dbc92347a60aee44d8300672878bc3114dce075b705735f09945add0.webp)

Proximal policy optimization objective 1:08:29 PPO compares the current policy’s probability of an action with the old policy’s. It multiplies both the raw ratio and a version clipped between 1 − ε and 1 + ε by the advantage A, then maximizes the smaller result.

![Proximal Policy Optimization slide stating “Maximize Likelihood ratio.”](https://assets.ai.engineer/sites/aiecode2025/sha256/32c11e0397cbe445f224d7bd2dcf9dc40a10efdc2de18d645d6b1952a5e9f279.webp)

PPO likelihood ratio 1:08:43 Han introduces the likelihood ratio by asking how much more likely the current model makes an action compared with the model that originally took it. The old model’s probability supplies the denominator.

![Clipped PPO objective with the old-policy denominator labeled as the model that created the action.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd28e556b1677b50fbeee9e47e226993fc2d93b5207f06e5f8dd1ac181429b20.webp)

PPO objective and old policy 1:09:04 The underlined denominator is the probability the old policy assigned to the action it generated. Dividing the current policy’s probability by that number measures how the likelihood of the same action in the same state has changed.

![Table compares four numerator and denominator values and their ratios, with notes on two cases.](https://assets.ai.engineer/sites/aiecode2025/sha256/704412383ca7cbcb64556a752a7c7b518c1592231743ada285178266d71f1290.webp)

Likelihood ratio examples 1:09:29 In Han’s hypothetical examples, unchanged probabilities give a ratio of 1 whether both are 0.01 or 0.99. Raising an action’s probability from 0.01 to 0.99 gives a ratio of 99. Reversing them gives about 0.01.

![A response to 2+2 repeats “Hello” before giving the correct answer, illustrating an unwanted response.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3e44bda89a14767e3c34159d767a12a7f1f1ae3d8721045e4fae43696a8b879.webp)

Reward-hacking example 1:10:41 A hypothetical response to 2+2 repeats “Hello” four times before landing on 4. Han uses it to show how rewarding the correct final answer alone can also reinforce an unlikely, unwanted reasoning trace.

![PPO objective highlights the epsilon clipping range, with an example from 0.8 to 1.2.](https://assets.ai.engineer/sites/aiecode2025/sha256/af84b84e863a88b7ea98980905c596bcb15c5f8e9ba6c7deb63af61e3e41d5fd.webp)

PPO clipping range 1:11:24 PPO clips the ratio of the new policy’s action probability to the old policy’s. With ε = 0.2, the clipping range is 0.8 to 1.2, limiting the incentive to make large policy updates.

![Reward equation includes a KL-related penalty for deviation from the reference model, with beta shown as 0.05.](https://assets.ai.engineer/sites/aiecode2025/sha256/de34e3f57339b61391a05c1d258431bd36837d2b9883aad00f0d7c8c7ce44722.webp)

PPO KL term 1:12:01 The KL term acts like a tax on drifting away from the supervised fine-tuned model. PPO subtracts a scaled log probability ratio from the reward, with β = 0.05 setting the penalty’s weight in this example.

![Diagram connects training prompts, generating and reference policies, completions, and a reward model.](https://assets.ai.engineer/sites/aiecode2025/sha256/915fa419bfff6b39cecf665e1bb5e6276f34d5e4e3ec3fd398dd646272b77bb7.webp)

GRPO removes the value model 1:15:53 GRPO drops the value model that estimates average reward. The diagram keeps the generating and reference policies together inside the agent, with a separate reward model that scores completions and sends rewards back.

![Policy-gradient equation highlights the baseline term and describes favoring actions with above-average rewards.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a35c55e38d7061bbfea6e75adba668cc8a405e26df5873cebbfe2f8ff4b2ddb.webp)

Group Relative Policy Optimization 1:16:39 The policy gradient weights each action by its return minus a baseline, Gₜ − b. Actions that beat the baseline get a positive weight. GRPO removes the value model that would otherwise estimate that baseline.

![Four sampled answers to 2+2 are shown as 0, 1, 2, and 4.](https://assets.ai.engineer/sites/aiecode2025/sha256/c2c389870613559ee970457e889d850db6b62fec91d56e41a3447f11c36677c6.webp)

Rollout by inference sampling 1:16:48 Han illustrates a GRPO rollout by asking the model the same question four times. For 2 + 2, the four possible completions shown end in 0, 1, 2 and 4. Together they form the group to compare.

![The sampled answers 0, 1, and 2 receive reward 0; answer 4 receives reward 1.](https://assets.ai.engineer/sites/aiecode2025/sha256/ffe1dfeb5630802864a9de23a32e41056c340352ae70bb353f57ee957b97e030.webp)

Score sampled answers 1:17:09 Each sampled answer gets a binary reward. For 2 + 2, the incorrect answers 0, 1 and 2 each get a red 0. Only the correct answer, 4, gets a green 1.

![Formula defines advantage as an individual reward minus the group mean, divided by the group standard deviation.](https://assets.ai.engineer/sites/aiecode2025/sha256/81c1a8299e33358b834d77acc7f8b7b4820c9c8db98e76bbe35b1269377418e7.webp)

Advantage as a Z score 1:17:21 GRPO computes each answer’s advantage from the rewards in its rollout. Subtract the group mean from the answer’s reward, then divide by the group standard deviation. That Z score replaces the need for a separate value model.

![Table lists four predictions, their rewards, a mean, standard deviation, and calculated scores; the displayed arithmetic is inconsistent with the listed rewards.](https://assets.ai.engineer/sites/aiecode2025/sha256/11b7e528a504de4da71be80a35aa126376f49712badd6293bec470196869596f.webp)

Taking Z scores 1:17:42 The correct answer, 4, gets the only positive score, so the update favors it over the three wrong answers. The table’s arithmetic is inconsistent. The four rewards average 0.25, while the slide uses 0.375 to calculate the scores.

![Four identical tables show predictions, rewards and displayed normalized scores for a 2+2 question.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e8c487a375dfffc1053a1b27ad94eb496e5ce5384a207e4149ff4b5ad2097a8.webp)

Why “Group Relative”? 1:18:25 GRPO compares each answer’s reward with the other rewards for the same prompt. Han intended each table to represent a different question, but all four show 2+2. The listed rewards average 0.25, although the tables display 0.375.

![Three prompts each have four colored arrows representing multiple responses.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a85b178dcdf5f9b3764a34997d3c2f87b76adfec64d85f6ceb4f22ca1d7baf5.webp)

Why “Group Relative”? 1:18:53 Each prompt branches into four model responses. The red arrows group answers to 2+2, the blue arrows group answers to 4+4, and the green arrows group Python solutions. GRPO computes reward statistics separately for each group.

![The GRPO objective includes a clipped policy ratio and a KL divergence penalty.](https://assets.ai.engineer/sites/aiecode2025/sha256/5369fcb29efd09442a5297be65fe54d0765a855403df5bb122f49717bad94ae1.webp)

GRPO full form 1:19:06 GRPO averages over G responses. For each one, it takes the smaller of two advantage-weighted terms using the original and clipped policy ratios. A separate KL penalty measures how far the policy moves from the reference policy.

![Links to a policy gradients chapter and a GRPO video.](https://assets.ai.engineer/sites/aiecode2025/sha256/59f55a0c4bdf444c8be8b778f460a81923aee7c835c7e50457bf73a8ba47c9cf.webp)

Resources 1:19:55 Before the Colab demo, Han recommends Nathan Lambert’s online chapter on policy gradients and Yannic’s video on GRPO for anyone who wants to revisit the math.

![A link to a Qwen3 GRPO notebook and an excerpt of a notebook comparison table.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f2a4508e536b85fb2ecc73d850e0c579d28e1248800a5b9aa1d835809868ce2.webp)

Colab GRPO Notebook 1:20:15 Han points to Unsloth’s Qwen3 (4B) GRPO notebook for the Colab demo. The shaded row identifies the GRPO example among the free notebooks, and the guide explains how to add a dataset, run the notebook and export the model.

![A diagram connects training prompts, an agent, completions, and a ground-truth reward; examples include an LLM judge, regex, format checks, and executable code.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c2cb564747fde70a0881844c759e6d2f09b7cacf23de836acda279deae963d3.webp)

Reward checks and policy training 1:38:30 The agent takes a training prompt, generates a completion and receives a reward that feeds into the policy update. The example awards 1 for a correct answer and 0 otherwise. An LLM judge, regex, format checks or executable code can assess the response.

![The Unsloth Qwen3 GRPO Colab notebook introduces running the notebook and links to data preparation, training, inference, and saving.](https://assets.ai.engineer/sites/aiecode2025/sha256/885b795ab8f64d18877e3266f17925c56e07578725bc80806b81b07bd13fbb58.webp)

Qwen3 GRPO notebook 1:39:36 Han opens Unsloth’s Qwen3 (4B) GRPO notebook in Colab. The introduction directs users to Runtime → Run all on a free Tesla T4 and links to data preparation, training, inference and saving. The runtime still shows Connect.

![A slide links to a Qwen3 GRPO notebook and shows a fine-tuning resources table.](https://assets.ai.engineer/sites/aiecode2025/sha256/1ce051a915bbfccd6debfabf23e28a49bb3ee4ab00f8b3207dac788f33377ce7.webp)

Colab GRPO Notebook 1:40:02 Back in Google Slides, Han has the Qwen3 (4B) GRPO notebook URL selected. The matching Colab notebook remains open in the next browser tab, and the shaded row below the link identifies the same model and training method.

![A diagram traces pretraining through fine-tuning stages to RLVR, with a separate path bypassing SFT and preference fine-tuning.](https://assets.ai.engineer/sites/aiecode2025/sha256/f078b12db99ddc76ac6cd33e29ce2225de7b7e1dd315355476fd56792cd6219a.webp)

Training paths to RLVR 1:45:39 Both paths start with a randomly initialized model and pretraining. The upper path adds supervised or instruction fine-tuning and preference fine-tuning. The red path goes straight from the pretrained model to RLVR, skipping both stages.

![A resources slide links to a policy gradients chapter and a video.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b0483ea389c460c94f5f029b459c6187a5e994087217b26db14e294099e0b2b.webp)

Resources 1:49:00 Han recommends Nathan Lambert’s regularly updated RLHF book, linking to the chapter on policy gradients alongside a video. He also suggests testing reward functions empirically and watching for rewards that stay at zero.

![Colab notebook introduction instructing users to run all cells on a Tesla T4 instance.](https://assets.ai.engineer/sites/aiecode2025/sha256/b83d9d57ade8585173a2628cb1ac2aabc5eaaa06ad7cf236d2c1bcc9265fe9d1.webp)

Qwen3 GRPO notebook introduction 1:58:26 Unsloth’s Qwen3 4B GRPO notebook opens with instructions to select Runtime → Run all on a free Tesla T4 Colab instance. The notebook covers preparing data, training the model, running it and saving it.

![Unsloth repository notebook table with the pointer over the Qwen3 4B GRPO start link.](https://assets.ai.engineer/sites/aiecode2025/sha256/d036b8082c289a7cd0d92f187ebc66e0b7d0b7e21a8754e223b3633593218630.webp)

Find the Qwen3 GRPO notebook 2:00:29 In the Unsloth GitHub README, Han points to Start for free in the Qwen3 (4B): GRPO row. That link opens the GRPO notebook in Colab. The Qwen3 (14B) notebook has its own link one row above.

![Colab code loads a Qwen3 base model with sequence length, LoRA rank, inference, and memory settings.](https://assets.ai.engineer/sites/aiecode2025/sha256/674f028ad7ea4a7c1eb4576c78943ff0f65ae141459dfdbd8ffb478e0cb2b20b.webp)

Qwen3 GRPO notebook setup 2:02:06 The installation cell checks for Colab before pinning vLLM to 0.8.5.post1 there. Han then configures Unsloth to load Qwen3-4B-Base with a maximum sequence length of 2,048, LoRA rank 32 and vLLM fast inference enabled.

![Resources slide with links to a policy gradients chapter and a video.](https://assets.ai.engineer/sites/aiecode2025/sha256/15fff802aa95a8c7ac509e13325d5ac10761534ac8c92030cba4d2cf91b0803a.webp)

Resources 2:02:19 The policy gradients chapter and video are still on screen as Han scrolls back through the deck to find the training diagram for the Qwen3 base model demo.

![Partially obscured diagram shows a path from pretraining to reinforcement learning that bypasses supervised and preference fine-tuning.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8ace2d341466d953cab08c1e75ed7e02d4554d754d5f695706ed3838cbc9857.webp)

Bypassing fine-tuning stages 2:02:25 Han maps the Qwen3 demo onto the red arrow. He plans to take the pretrained base model at the dark blue dot straight to RLVR at the green dot, skipping supervised and preference fine-tuning.

![Colab code configures LoRA target modules, alpha, gradient checkpointing, and a random seed.](https://assets.ai.engineer/sites/aiecode2025/sha256/46297e0ee6bbc6896d8194d90989d7bb4d5f7df93c7c8cc494f280183ee738b3.webp)

Configuring LoRA 2:03:47 Han applies LoRA to seven projection modules. He recommends setting alpha to twice the LoRA rank to speed up training and uses Unsloth gradient checkpointing to reduce memory use.

![Colab code defines reasoning and solution markers and a system prompt for a legal case.](https://assets.ai.engineer/sites/aiecode2025/sha256/075027fbda45461ea2377d56a1c3024d452b25e673843e94546aa161c26957ed.webp)

Custom reasoning and solution markers 2:04:17 Han rewrites the system prompt for a legal case. He even misspells the markers around the legal reasoning to show how freely you can choose them. The final answer still goes between and .

![Colab code shows custom reasoning markers with example think tags highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/672a288bbad532ff62cc91a153f592cbf7dcb287eef13f3ab5710384bc874232.webp)

Example think tags 2:05:43 Han highlights DeepSeek’s and tags beside his own and markers. Both pairs serve the same purpose. You can choose the format when designing the prompt and reward.

![Colab code shows the chat template's message loop and generation prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/97f6f3d85fc68bd3dafe8411d7c19a0cd1935052b069c7fe7b9af4b247784dfc.webp)

Chat template message handling 2:06:01 The template copies each user message into the prompt and ends each assistant reply with an end-of-sequence token. When it’s time to generate a new reply, it appends the opening reasoning marker so the base model can continue from there.

![Colab code shows the beginning of a chat template, including system and message handling.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7f9a562e916139ab551b98aecfd540b911b1604d6b35b221b5dca34d43c97af.webp)

Chat template setup 2:06:05 Han gives the base model a chat template. If the conversation starts with a system message, the template uses it and skips it in the message loop. Otherwise, it inserts the default system prompt and processes every message.

![Colab displays a tokenizer chat-template example with arithmetic questions and formatted output.](https://assets.ai.engineer/sites/aiecode2025/sha256/dfff3394d0de7a3699c24c8bef9a98aa762e9a37431ea463ecb908c7791c1c7d.webp)

Applying the chat template 2:06:42 The tokenizer turns a worked 1+1 example and a new 2+2 question into one prompt. The displayed text ends at . That’s where the model would begin generating its reasoning and answer for 2+2.

![A Colab notebook introduces a filtered math reasoning dataset for priming the model and shows dataset-loading code.](https://assets.ai.engineer/sites/aiecode2025/sha256/71da39c47066559306e1794ee2d8b65b41b7859b8593fbbb9a17c8f9184debff.webp)

Pre-fine-tuning for formatting 2:07:36 Before reinforcement learning, Han plans to teach the model the custom GRPO format with about 59 worked examples. They come from a subset of NVIDIA’s Open Math Reasoning dataset filtered for high-quality DeepSeek R1 traces.

![A diagram traces random initialization through pretraining, supervised fine-tuning, preference fine-tuning, and RLVR.](https://assets.ai.engineer/sites/aiecode2025/sha256/992bead09258bb36826773104ea9142489d851f60149b0d66d01ab98521e1ab7.webp)

Model training stages 2:07:52 The diagram traces a path from random initialization through pretraining, supervised or instruction fine-tuning, preference fine-tuning and RLVR. Han says jumping straight from the blue pretrained model to green RLVR failed in his experiments. He recommends supervised fine-tuning first to avoid getting zero reward repeatedly.

![Highlighted notebook code converts expected answers to numbers and selects rows with numeric values.](https://assets.ai.engineer/sites/aiecode2025/sha256/0883d0dda958fdf72917baace654b084f288d32a60f2bd2dd1b6653eb7175a80.webp)

Filter numeric answers 2:08:14 Han filters the examples by whether pandas can parse the expected answer as a number. Failed conversions become NaN, and the code keeps only rows that pass the check, along with each problem and its generated solution.

![A notebook displays a table of expected answers, problems, and generated solutions, with long entries truncated.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b344a19e1309c75f5c2acb17a23bfb26305aa2c4f5acb5ec7ca227851c66dd9.webp)

Filtered reasoning dataset 2:08:21 Each math problem sits alongside its expected answer and a generated worked solution. Han uses DeepSeek-R1 to produce these examples so the model can learn how to reason during supervised fine-tuning.

![The bottom of the dataset table shows additional truncated rows and a total of 7,507 rows and three columns.](https://assets.ai.engineer/sites/aiecode2025/sha256/d925e20e721e253d3bd70892cd965ab30236f0d1d52d014659f12db7d407d4e4.webp)

Filtered dataset row count 2:08:40 The filtered table contains 7,507 rows across three columns, even though the row indices reach 19,250. Han recalls using only about 600 rows for the initial supervised fine-tuning step.

![Colab notebook shows an answer extraction function returning the dataset solution.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1cea7c65d724ddca206de39ede1edbf625ea4a52310ebe427b5041b11dc3ad8.webp)

Extracting dataset answers 2:09:13 GSM8K uses #### to mark the final answer. Open R1 already stores the answer in the solution field, so Han leaves the splitting code commented out. The first example returns '34' unchanged.

![Colab notebook begins mapping dataset rows into system and user prompts and an answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/76b088fc681ea6efa7690cb8393b641bb5dbcba48fea064b9a27330d092a2693.webp)

Mapping the dataset 2:09:21 The mapping turns each row into a two-message prompt. The system message supplies shared instructions, and the user message carries the row’s question. The extracted solution goes into a separate answer field.

![Colab notebook compiles a regular expression for a solution section with an optional end-of-sequence token.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ec85b618cb5d2ebabb7a422ca927c4c78374758563e4dc957061b2f9f65270a.webp)

Matching the solution format 2:09:29 Han’s regular expression looks for , then captures the text between and . It allows trailing whitespace and an optional end-of-sequence token. The pattern shown does not require an opening reasoning tag.

![Colab notebook tests extracting an answer surrounded by extra spaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/5e7dc4f4ed8ba4734eecc664951ee1cb73f7d8c7687a694cde5efcec753e91c1.webp)

Testing solution extraction 2:10:15 Han tests the matcher twice, first with line breaks around 2 and then with extra spaces. Both tests find the answer inside the solution tags. The returned strings preserve the whitespace around the number.

![Code awards three points for a matching response and otherwise leaves the score at zero.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0bc61b6f20869541c1b8140bf672c7f0e9547145efbe4df57c04e2d20e79ae4.webp)

Exact-format reward function 2:10:31 Each completion starts at zero. If the response matches Han’s handwritten regular expression, it earns 3 points. A mismatch stays at zero. This reward checks the response format without grading the math.

![The exact-format reward function adds an else branch that subtracts three points.](https://assets.ai.engineer/sites/aiecode2025/sha256/f916a272bbb7b058df69c98a923df941f7bb622e6456a5b17da31bef4f5e29dd.webp)

Penalizing a format mismatch 2:11:06 Han adds an else branch that gives a format mismatch −3 points while a match still earns +3. He then introduces a separate way to give partial credit by counting which expected markers appear in the response.

![Code awards half a point for each formatting marker appearing once and subtracts one otherwise.](https://assets.ai.engineer/sites/aiecode2025/sha256/800afa1e0211ed1be4c353c1fd366955a4d1b3cef693be79da87c4d63b852eeb.webp)

Partial-format reward function 2:11:20 The function checks three formatting markers independently. Each earns 0.5 points if it appears exactly once and costs 1 point if missing or repeated. The opening reasoning marker gets a pass because the notebook already prepends it.

![Diagram linking random initialization, pretraining, SFT and IFT, preference fine-tuning, and RLVR.](https://assets.ai.engineer/sites/aiecode2025/sha256/4db789bb6772d49bb1243fd6015de9d2174ed507ed6d38b9879c3576c6bfa06a.webp)

Model training stages 2:12:03 A winding black arrow traces the model from random initialization to pretraining. Colored arrows then lead through a shared SFT/IFT stage, preference fine-tuning and finally RLVR.

![A slide asks what 2 plus 2 is, with 4 and 3 highlighted and letter answers marked in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/db83a1b6e0f3f9510bf2eabf3c903523bb9248bbce534bf60810712b07da9609.webp)

Rewarding better answers 2:12:06 For 2+2, a purple arrow points up at 4. A green arrow points down at 3, while red double arrows push B and D down harder. Han uses the contrast to show why a near miss can deserve a smaller penalty than an unrelated answer.

![Notebook code scores numeric guesses by their ratio to the true answer and penalizes wrong or invalid answers.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ef8a2e82170cbb8071eb029c9a81a593bc99e62125b24f0abf948582d361214.webp)

Distance-based reward 2:12:23 Han divides the guess by the true answer. A ratio from 0.9 to 1.1 earns 2 points. The rest of the 0.8–1.2 range earns 1.5. Guesses outside that range lose 2.5 points, and a failed calculation costs 4.5.

![Notebook code awards five points for an exact answer, fewer for a whitespace-normalized match, and scores numeric proximity.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f0260d237ca00e0c54cbe375e4c68740b9a596ad755933e2c398111d944d737.webp)

Exact and approximate answer rewards 2:12:46 An exact answer earns 5 points. If stripping leading and trailing whitespace makes the strings match, the reward drops to 3.5. Only then does the function try numeric proximity, awarding up to 2 points for a close guess.

![Below the reward code, notebook text explains extracting a number from a sentence and removing commas.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c80b0dd78f7cebdf0f4973f97816c21ec03368c325d5518468471ba0726c174.webp)

Preparing numeric answers 2:12:58 A model can bury the answer in a sentence. The notebook shows how to turn “The solution is $20” into 20 and explains why numbers such as 123,456 need their commas removed before numeric comparison.

![Notebook code tests a regular expression on solution strings and displays the extracted numbers.](https://assets.ai.engineer/sites/aiecode2025/sha256/faab32aa8b7b72b2e4637a5501ab70334d1a0af0b80df785081f4d867def359d.webp)

Testing numeric extraction 2:13:03 Han tests the regular expression on four solution strings. It extracts 0.34, 123,456, −0.234 and 17, even when the tags touch the number. The output still contains the comma, leaving cleanup for a separate step.

![Colab code converts answers to numbers and assigns rewards for correct or incorrect guesses.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd2a37f2d911cd330c0ba20d112a4c56d78f701a16c2d77938dc918919699006.webp)

Numeric answer rewards 2:13:33 The function removes commas from the guess and converts both answers to floats. Equal values earn 3.5 points and unequal values lose 1.5. A missing guess loses 2.5, while a conversion error scores zero.

![Colab code calculates a token-length quantile and filters the dataset.](https://assets.ai.engineer/sites/aiecode2025/sha256/21d42d5223b15b6f57fc6f58ab05b6f371a6921b8c68053218b9f348335ee19c.webp)

Filter dataset by prompt length 2:13:50 The notebook counts tokens in each prompt and uses the 90th percentile as the cutoff. It keeps examples at or below that length and drops the longer prompts before training.

![Colab code sets prompt and completion lengths and vLLM sampling parameters.](https://assets.ai.engineer/sites/aiecode2025/sha256/428bc993e90bd86de769da85558e5da4e807e5691f84f03b46acf4fe49376b7a.webp)

Configure sampling parameters 2:13:56 Han adds one token to the prompt limit and gives the completion the remaining sequence length. He sets vLLM’s top\_p to 1.0 so that top-p sampling leaves the full distribution available, with min\_p set separately to 0.1.

![Colab code sets temperature, learning rate, optimizer, batch size and generation count.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3595df2337a44247542d858ffdc3eecaa17b73dc5372d30ea5318286669c6a0.webp)

Configure GRPO training 2:14:30 Han sets the GRPO temperature to 1.2, at the upper end of his usual 1.0–1.2 range. Higher temperatures produce more varied responses, but he warns that pushing the temperature too high can make the output incoherent.

![Colab sampling parameters with min_p set to 0.1 and highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec00b4b9a6cfcc98d4812e51dbcc60b7fd0bd87772655e2f1b4e2f2c43e06bf6.webp)

Review minimum probability 2:14:56 Han highlights min\_p = 0.1 in vLLM’s sampling settings. He recommends pairing min-p sampling with higher temperatures. The notebook uses 1.2, while the paper he mentions paired the same min\_p with 1.5.

![Colab training configuration highlights four generations and shows batch, length and training-step settings.](https://assets.ai.engineer/sites/aiecode2025/sha256/25029e9f679b0d65d62220fecc062d2c3ae8e21bfcb538a0558ec9da9db861ec.webp)

Review GRPO generation count 2:15:10 The highlighted num\_generations = 4 tells GRPO to generate four candidate answers for each prompt. For 2+2, that means four attempts at the same question. The notebook suggests lowering the count if memory runs out.

![A slide contrasts more good with less bad and shows annotated possible answers to 2+2.](https://assets.ai.engineer/sites/aiecode2025/sha256/c104843c65ca55cfa91c4fe66d44cce03ff4d596cde249d710721bd9a433bda0.webp)

Goal of reinforcement learning 2:15:21 For 2+2, an upward arrow marks the correct answer, 4. Downward arrows mark 3, B and D. The sketch shows what reinforcement learning should change over time: make correct answers more likely and wrong answers less likely.

![Three prompts have colored arrows representing multiple responses to each.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf43c85cd1e34d4e867e70937c1eaf8228eebc78cfa489d1ddd3d0808c149126.webp)

Why group relative? 2:15:26 Four arrows fan out from each prompt. The red arrows group answers to 2+2, the blue ones group answers to 4+4, and the green ones group Python solutions. GRPO compares responses within each prompt’s group.

![A notebook displays early training steps with loss, reward, completion length, KL and formatting reward columns.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ae692f8b09b406b731ab849cbc2fec33f5ab655c3f518c6792ea0432034b25c.webp)

Training metrics and rewards 2:16:42 Reward jumps from −7.5 at step 4 to +13 at step 5, then falls back to −7.5 at step 6. Han attributes the early spike to chance. He says the training run took 2 hours and 54 minutes on free Colab.

![A notebook shows generated text, an empty extraction result, a completed progress bar and early training metrics.](https://assets.ai.engineer/sites/aiecode2025/sha256/c624bc3ed43f837ec84c0e5bc85f92fdc12d62abda63633b515f33fe2d0da702.webp)

Training output and metrics 2:16:46 The 100-step run took 2 hours and 54 minutes on free Colab. The first four rewards are negative, then step 5 scores +13. Han uses that jump to explain how GRPO reinforces good answers that the model happens to generate.

![Colab training table showing steps 9–19, including a positive reward at step 11.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f98dc36e91456334c724ff0813bbfc8217cbcc299a555dd8a04f3c0befe57ee.webp)

GRPO training rewards 2:17:20 After +13 at step 5, the next five rewards are negative. Han highlights +11 at step 11, then scrolls past another run of positive scores at steps 13–15. These occasional successes give GRPO examples to reinforce.

![Colab training table showing steps 91–100 and their reward values.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1164832683e50215acde65ebe1a142843f65224b58bbf29d52a0c9d73a6c2ef.webp)

Later GRPO training rewards 2:17:38 Han expects rewards to rise over time, but the final ten steps still split evenly between positive and negative scores. Rewards climb from +2.75 to +5.875 across steps 96–98, then fall to −7.5 for both remaining steps.

![Colab table with training loss, reward, completion length, KL and format reward headings; a window preview covers part of the table.](https://assets.ai.engineer/sites/aiecode2025/sha256/e4dacbeb7c4d5f731cf80397396aa44ad74591102e5a58feae8e229ff833b429.webp)

GRPO training metric headings 2:18:20 Han returns to the column headings to explain two ways to track a reasoning model. Completion length measures how long the reasoning runs, while KL divergence measures how far the trained model has moved from the original.

![Colab table showing completion lengths and reward values across several training rows.](https://assets.ai.engineer/sites/aiecode2025/sha256/940507d7404210e86472b528dd3411f69fd6bce9084282464e7d36da86314e9e.webp)

GRPO training reward metrics 2:19:27 A model can learn the requested format and still get the answer wrong. Han points to the last two columns to check answer quality. Three later rows have identical format rewards, yet their answer scores rise from 0.625 to 2.5.

![Colab training table showing steps 67 through 77, with values in steps 74 and 75 selected.](https://assets.ai.engineer/sites/aiecode2025/sha256/c35f197ab522a932115ecdcc6508c2e6f5b9d1641243f5aaee0558f1698e6b27.webp)

Training steps 2:19:48 Han selects two positive rewards, +2.75 at step 74 and +1.875 at step 75. The steps immediately before and after both score −7.5. He uses that contrast to show how GRPO can reinforce occasional good answers amid repeated misses.

![Colab output showing training configuration, a partially visible math question, its supplied answer, and the start of a model response.](https://assets.ai.engineer/sites/aiecode2025/sha256/74b469d3b26db885f39e4ee287c92cc91ede56784790554eca468563ae1ab5f3.webp)

Model response example 2:20:06 Han scrolls back to an early divisibility problem. The notebook lists 22 as the reference answer. The model starts by calculating each power in the set, reaching 4⁴ = 256 in the visible excerpt. Its final answer is still out of view.

![Colab notebook showing a partial reasoning trace, completed training progress, and reward metrics.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cc8adbd854dcbc2468883b830a6765359cc876a1b30ec9c68b96876c735e603.webp)

Model response to divisor problem 2:20:19 The reference answer is 22. The model lists the powers from 1¹ through 10¹⁰, then repeatedly second-guesses which divisors count. The response cuts off mid-sentence, and the notebook extracts no answer.

![Colab output shows an excerpt of algebraic substitution and simplification.](https://assets.ai.engineer/sites/aiecode2025/sha256/eaf5d4ff058167497485ee692f586a45e0f3c988ea5c782939b2c1919bb93438.webp)

Algebraic reasoning output 2:20:38 Han scrolls through a sample of GRPO output. The model solves equation 2a for A, substitutes it into 3a and clears the denominator to get B = −C/2. It then starts to substitute that result back into 2a.

![Colab code prompts the model for the square root of 101 and configures sampling.](https://assets.ai.engineer/sites/aiecode2025/sha256/c602e53ba5f6d6952ce95e971e835f5051c44996ad4b23ff9fd50e0c146d5781.webp)

Square-root generation prompt 2:20:44 Han picks √101 because √100 is simply 10. To establish a baseline, he calls the model without a LoRA adapter and allows it to generate up to 1,024 tokens.

![A Colab notebook displays a model reasoning through the square root of 101.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a7769b68fa15ad272f0bcb52ca091e0855634eed1314b5052897b68941b8bbc.webp)

Square-root generation before and after GRPO 2:21:35 Asked for √101, the base model imitates a Q&A page and wanders off to meters per kilometer. After GRPO, it brackets the answer between 10 and 11 and squares decimal guesses to get closer. It still makes arithmetic errors.

![A Colab output estimates the square root of 101 and displays a proposed solution.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3e793157f452174f4d16fa91b6567f8ac10c1e00092dd14cbe1360f8190b1d2.webp)

Square-root reasoning result 2:21:45 Han credits GRPO with generating the steps that narrow √101 to between 10.04 and 10.05. The model’s prose gives 10.0499875, but its boxed answer and solution tag give 10.049875. Han doesn’t know whether 10.049875 is correct, though he thinks it’s probably very close.

![Unsloth documentation lists reasoning notebooks for Qwen, Gemma, Llama and other models.](https://assets.ai.engineer/sites/aiecode2025/sha256/ccfe31fbaaaf7e5512c8ffeb6d41990a7f182960664df3598776b20d59fe65ef.webp)

Unsloth GRPO notebooks 2:23:05 Han points to Unsloth’s Llama 3.2 (3B) notebook as an example of running GRPO on an instruction-tuned model. The earlier demo used a base model, but Han recommends starting with an instruction-tuned model for efficiency.

![A Colab notebook displays training metrics for steps 95 through 100.](https://assets.ai.engineer/sites/aiecode2025/sha256/79018903bc1fdc2359af6d039eb785ad41a91e889ad3c4ed85c955bd599f3075.webp)

Colab training output 2:24:55 Han scrolls from a model calculating gaps between event years to the training metrics for steps 95–100. He explains that KL divergence tracks how far the model has drifted from its starting point. Larger values indicate more drift.

![A completed training run lists 59 examples, two epochs, 118 steps, and early training losses.](https://assets.ai.engineer/sites/aiecode2025/sha256/5af093eb72ab8980e0734f6a3ff014ce4995a7392934a25900610357b131b884.webp)

Priming training loss 2:25:21 Han highlights the loss of 0.6449 at step 5 of the priming run. It falls to 0.3896 by step 20, then climbs back to 0.4751 by step 35. The early decline comes with some fluctuation.

![Later training losses and the completed output for 118 steps appear in the notebook.](https://assets.ai.engineer/sites/aiecode2025/sha256/c65b2b2fd0d660f188bca529f2a942e53ebfada857f6ae4f50987681f5b9e32d.webp)

Completed training output 2:25:40 Training loss fluctuates through the last few checkpoints, dropping from 0.2610 at step 100 to 0.1807 at step 115. The completed 118-step run reports an overall training loss of about 0.3486.

![Notebook code filters examples by sequence length and displays a dataset shape of 59 rows and 5 columns.](https://assets.ai.engineer/sites/aiecode2025/sha256/704fce4df0488d6453940885eccfe1eaf954086ceeb78c25ea5097d2a37996de.webp)

Filter the fine-tuning dataset 2:25:55 The notebook counts tokens after applying the chat template and keeps examples that fit within half the maximum sequence length. Filtering out longer reasoning traces leaves 59 rows and 5 columns.

![Colab output sets up equations for a pennies-and-nickels problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/b50b1f95f8acc88c66240bfcb16be2c597113d244e7aeee72da80e42edee40c2.webp)

Model reasoning example 2:26:05 Before GRPO, the fine-tuned model turns a coin-counting mistake into two equations. Jenifer has 82 cents, but her brother counts nickels as dimes and gets $1.47. Subtracting the equations eliminates the pennies.

![Colab shows generation settings above the beginning of a math-problem response.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b352d541c84c58d9bcfc32aef3f80d1117e8c8d85bed323008a687564eb55a1.webp)

Generating the reasoning example 2:26:11 Han tests the fine-tuned model before GRPO with temperature set to 0 and a limit of 1,024 new tokens. The stream includes the prompt, so readers can compare the requested format with the model’s opening equations.

![Colab output solves for 17 pennies and displays the formatted solution.](https://assets.ai.engineer/sites/aiecode2025/sha256/9f84ff728655a4f91cc35f4cc4be7f9b6ba362cb016deab3b6b78ec53bbe8a86.webp)

Completed reasoning example 2:26:25 The model substitutes 13 nickels into the 82-cent total and gets 17 pennies. It closes the working-out section and puts 17 between the solution tags, following the requested format before GRPO.

![Colab clears the dataset and GPU cache above a data preparation section.](https://assets.ai.engineer/sites/aiecode2025/sha256/80a7853a14837f75e51091059da9adc558f0abd73b035fe3acbd4ce9a26fc6b2.webp)

Preparing for GRPO 2:26:31 After confirming the response followed the requested format, the notebook deletes the priming dataset, clears the CUDA cache and runs garbage collection. The GRPO data prep uses Open R1 Math and lists GSM8K as an alternative.

![Colab training output shows 59 examples, two epochs, 118 steps, and training loss values.](https://assets.ai.engineer/sites/aiecode2025/sha256/69bf5a70ae22fa149b0719c6d8c564ec1e404ccf7040ccc725dc55fafc5fd47a.webp)

Fine-tuning training output 2:26:48 Asked whether 7,000 examples are required, Han says fewer can work. The notebook shows how this run reached 118 steps. It processed 59 examples twice, one per batch. Training loss fell from 0.6449 at step 5 to 0.4193 at step 15.

![Colab code configures a Qwen3 14B base model, LoRA rank, sequence length, and GPU memory utilization.](https://assets.ai.engineer/sites/aiecode2025/sha256/be5dd9ab87b9d8ce780c0305ffb71d0a288fa5ed0454ec2148e2d4282d26e27d.webp)

Model configuration 2:27:45 Han changes the model name in the Qwen3 4B notebook to Qwen3-14B-Base. He uses a smaller model for the Colab demo because of the GPU limits and cautions that scaling up may require a better GPU.

![A slide shows three prompts, each with several colored arrows representing responses.](https://assets.ai.engineer/sites/aiecode2025/sha256/2fee718a3857223a3f6afee8d5a1929dc6978a0a7e0896155421e40fc6a00bcf.webp)

Why group relative? 2:29:42 Each prompt branches into four possible responses. The colors show which responses belong together for comparison in GRPO. The two arithmetic questions each get their own group, as does the Python coding request.

![A diagram traces paths from random initialization through pretraining, supervised fine-tuning, preference fine-tuning, and RLVR, including a bypass path.](https://assets.ai.engineer/sites/aiecode2025/sha256/930efe5f8f03477245b807b59478d9265b5368b85cf78a4ecf1e0f762326288a.webp)

Training paths 2:29:47 The red path goes straight from pretraining to RLVR, skipping supervised and preference fine-tuning. Han explains why the base-model Colab demo still uses supervised fine-tuning first. Otherwise, the early rewards can stay at zero for a long time.

![Unsloth documentation lists GRPO reasoning notebooks for several model families.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b5b97030cebd659a4c165dc557375e5f24115548ebf466418f89e2923822076.webp)

GRPO reasoning notebooks 2:30:21 Han points to Unsloth’s Llama 3.2 3B notebook as an example of going straight to GRPO. It starts with an instruction-tuned model that already knows how to chat and answer questions, so the notebook skips a separate supervised fine-tuning step.

![Colab notebook showing LoRA target modules, rank, alpha, and gradient checkpointing settings.](https://assets.ai.engineer/sites/aiecode2025/sha256/16e354460b6c3014099a6b4b8c32eca0b25cc2e6c05d5fdb3e179c57825f6bf6.webp)

Qwen3 GRPO LoRA configuration 2:31:04 The Qwen3 notebook applies LoRA to seven projection modules, sets alpha to twice the rank and enables Unsloth gradient checkpointing to reduce memory use. Han explains that the GRPO trainer handles the token probability calculations.

![Colab notebook calculates the maximum tokenized prompt length and displays 287.](https://assets.ai.engineer/sites/aiecode2025/sha256/1da3605eb4215286631f94f72d2f5f37c701bd5e13e6d23ce9107108f7dccc15.webp)

Llama 3.2 GRPO prompt length 2:32:01 Before training, the Llama 3.2 notebook applies the chat template and counts tokens for each prompt, including the generation prompt. The longest of 7,473 examples takes 287 tokens, giving a lower bound for the prompt limit to avoid truncation.

![Diagram shows a path from random initialization through pretraining, with routes through SFT and preference fine-tuning or directly toward RLVR.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4afe045f9603f57549ec8b7c6f057a540c83b01ef511bab477c9aa013a58e02.webp)

Training paths to RLVR 2:32:14 From random initialization, both routes lead through pretraining. The upper route adds supervised or instruction fine-tuning and then preference fine-tuning. The red shortcut bypasses both stages to reach reinforcement learning with verifiable rewards.

![DeepSeek R1 quantization slide with Flappy Bird examples and notes on selectively quantizing model layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/fcf00cf03649b01fc40153f09e2da073e312fc08f8a2259b782f952220ccb9ad.webp)

DeepSeek R1 dynamic GGUF quantization 2:32:24 Unsloth reports that 1.58-bit DeepSeek R1 generated a working Flappy Bird game in a three-try test alongside the original 8-bit model. For R1-0528, Unsloth keeps some layers at higher precision, such as 4 bits, and uses fewer bits for mixture-of-experts layers.

![A train photograph and a table comparing descriptions from 16-bit, default 4-bit, and Unsloth quantized models.](https://assets.ai.engineer/sites/aiecode2025/sha256/ebeecca1b772a2a4dc71506f6eb0ac2be054661986bf849fef40bc7f1622c2ab.webp)

Qwen2-VL quantization example 2:34:27 With every layer quantized to 4 bits, the 1.36 GB model mistakes a train for a coastal scene. Unsloth keeps some layers at higher precision and recovers the 4.11 GB model’s exact caption at 1.81 GB.

![Activation and weight quantization error plots for Qwen2-VL-2B-Instruct, each showing prominent outliers.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5a9e2443020443f7517bf1962bcc49287a20c85e82bec6a028da18a0b2306d9.webp)

Qwen2-VL quantization errors 2:35:14 Qwen’s activation error peaks in the first few layers, while one weight-error spike towers over the rest. Han uses those outliers to identify layers worth keeping at higher precision without testing every combination.

![Plots of activation and weight quantization errors across Pixtral-12B parameters.](https://assets.ai.engineer/sites/aiecode2025/sha256/2dd10c6cb93a478d5c611d7472f262ef9ab62165f8d1bf47780820afbe87bc1b.webp)

Pixtral-12B Quantization Errors 2:36:26 Pixtral’s activation error stays high across a broad stretch of parameters before dropping sharply around 50. Weight-error spikes recur farther along. Han recommends leaving the entire vision module unquantized.

![Table listing super weight locations for several language models.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd8324065beb02baf19f71b0f30e15b3bc10dd8a87ba00db27065c4fb39dc050.webp)

Super Weight Directory 2:36:38 Every super weight in the directory sits in an MLP down projection. For Llama 7B, the table pinpoints a single entry at layer 2, coordinates \[3968, 7003\]. Han explains that even a small weight can cause a dramatic accuracy drop when zeroed out.

![Three plots show down-projection activations and the effect of removing a super weight.](https://assets.ai.engineer/sites/aiecode2025/sha256/7669a8f3ccba434315010a60493fd2cefb638d17cd5a061f9a4b1e77620b9ff6.webp)

Identifying a Super Weight in Llama-7B 2:37:34 At layer 2, unusually large input and output activations in Llama-7B’s down projection point to channels 7003 and 3968. Removing the corresponding super weight cuts the magnitude of the activation that persists through later layers by 75%.

![Table comparing MXFP8, MXFP6, MXFP4 and MXINT8 element and scale formats.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0a048e758f2783d017457f2f2ddb5ddf514e2a3743a7cd6a41877c7e24108c6.webp)

MX Format Parameters 2:38:21 All four MX formats share one 8-bit E8M0 scale across a block of 32 elements. What changes is the precision of each element. MXFP4 uses just 4 bits per value, compared with 6 for MXFP6 and 8 for MXFP8 or MXINT8.

![Hardware throughput comparisons and tables of floating-point formats and values.](https://assets.ai.engineer/sites/aiecode2025/sha256/fbde4db1b2e916028441e04c9dfb465c351615832776f963c5d62896d9718146.webp)

Blackwell Hardware and Floating-Point Formats 2:38:53 The GB200 comparison lists 10 PFLOPS at FP16/BF16, 20 at FP8/FP6 and 40 at FP4. Han argues that lower precision has driven much of the gain in GPU throughput and speculates that FP4 may be the last big step.

![Slide reading “Use torch.compile!”](https://assets.ai.engineer/sites/aiecode2025/sha256/c0d1cbdb62323283a65758895544db1aed9e90847179d325b9fb719fc484bc63.webp)

Use torch.compile 2:40:49 Han recommends trying torch.compile on individual functions. He says it usually reduces memory use and sometimes speeds up training, with many options available to tune.

![A code listing of torch.compile configuration options and their values.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7960ee6cf35502f5b75085354ed2a690fe25d734de7d8b7dc869813fa852368.webp)

torch.compile configuration options 2:41:18 The configuration shows local autotuning and FX graph caching enabled, with remote cache settings left at None. Han says there are ten more pages of options to explore for faster, more memory-efficient training.

![Thank-you slide inviting viewers to visit GitHub, Discord, and the project website, alongside a sloth holding a heart.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0682409a788d3720fa6ad54cad97cd3980bfb9e7420ae808a79c4f60409987a.webp)

Thank you 2:41:56 Han closes by inviting viewers to star Unsloth on GitHub, join its Discord to ask reinforcement learning questions, and visit the project website.

![A reminder to grab stickers beside a grid of expressive sloth illustrations.](https://assets.ai.engineer/sites/aiecode2025/sha256/2843c1abd9e6481cb3d31126c24dd70fb74594cbb545ce3b1ef66776516ab9be.webp)

Grab stickers 2:42:06 A grid of 12 sloth stickers shows reactions from laughter to shock. Han reminds attendees to pick some up and mentions that some designs are available for a limited time.

Read the talk

## From Reward Functions to Dynamic Quantization: Daniel Han’s Practical Guide to Efficient Language Model Training

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 946 seconds](https://ai.engineer/api/talk-essay-media/3679efaa2a7a72f32dc392c91a3f2042d9b33695be19b55c53ca579190f8eac4)

From Reward Functions to Dynamic Quantization: Daniel Han’s Practical Guide to Efficient Language Model Training

Daniel Han explains how supervised fine-tuning, verifiable rewards, GRPO, careful sampling, selective quantization, and compiler optimizations fit together—and why reward design and efficiency matter more than algorithmic mystique.

From a talk by [Daniel Han](https://ai.engineer/speakers/daniel-han)

At a glance

### Ideas worth remembering

- Use an instruction-tuned checkpoint or a small supervised **priming** stage before GRPO when a base model cannot reliably produce rewardable outputs; otherwise training can remain stuck with zero useful signal. [36:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2190s) [1:28:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5321s) [2:30:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9016s)
- **GRPO** replaces a separately trained value model with statistics from multiple responses to the same prompt, while **RLVR** can replace a learned reward model with directly verifiable reward functions. [48:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2884s) [1:16:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4576s) [1:17:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4643s) [1:50:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6617s)
- Treat **reward design** as the central engineering problem: combine correctness, format, and partial-credit checks carefully, and remember that a correct final answer does not prove the reasoning trace is valid. [1:30:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5435s) [1:35:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5750s) [1:37:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5867s) [2:09:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7743s) [2:11:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7878s)
- Maintain sampling diversity, balance rollout count against memory and compute, and monitor answer-correctness rewards rather than assuming that improved formatting means the model has learned the task. [1:23:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5021s) [1:24:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5084s) [2:14:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8082s) [2:17:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8276s) [2:19:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8340s)
- Apply **dynamic quantization** selectively: inspect activation and weight quantization errors, preserve sensitive layers at higher precision, and avoid assuming that only large-magnitude weights matter. [2:32:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9168s) [2:35:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9313s) [2:36:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9378s) [2:37:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9439s)
- A higher reward after reinforcement learning leaves open whether a model learned a new capability or drew on one it already had. It’s also unclear how far a model should move from its starting checkpoint or how well subjective rewards scale. [41:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2519s) [47:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2830s) [1:21:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4870s) [1:39:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5998s) [2:23:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8624s)

01 [10:57 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=657s)

### Training happens in stages, and each stage changes what the model can do

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 866 seconds](https://ai.engineer/api/talk-essay-media/d193ce5220b48e9b06ce1d76fbb76bf39b690900cb6e1c00d261059ba38d0455)

Training happens in stages, and each stage changes what the model can do

Daniel Han frames modern language model development as a sequence of optimization stages rather than a single leap from random weights to a capable assistant. **Pretraining** teaches next-token prediction over broad data; **mid-training** can emphasize higher-quality material and extend context length; **supervised fine-tuning (SFT)** teaches conversational or instruction-following behavior; and later stages include preference optimization and **Reinforcement Learning with Verifiable Rewards (RLVR)**. He distinguishes RLVR from preference fine-tuning because it uses reward functions tied to outcomes that can be checked. [13:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=782s)

This progression also explains naming conventions that otherwise look inconsistent. Han identifies pretrained and instruction-tuned variants through labels such as **PT**, **IT**, **Base**, **Instruct**, and **Chat**, while noting that naming practices vary across model families. The practical distinction is that a base model primarily continues text, whereas an instruction-tuned model has already been adapted to answer requests in a more conversational format. [10:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=657s)

Although Han says reinforcement learning can be applied directly to a pretrained model, he argues that skipping SFT is usually inefficient. A base model may not reliably produce answers in the format a reward function can recognize, leaving training runs stuck with little or no useful reward signal. His recommended path is to begin with an instruction-tuned checkpoint or briefly **prime** a base model with supervised examples before applying reinforcement learning. [15:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=948s)

02 [16:41 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1001s)

### Reinforcement learning turns outcomes into changes in model behavior

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 1060 seconds](https://ai.engineer/api/talk-essay-media/f9435a90d9556489c2bb6238ffc2b8126a2eeceb8d777e1d4b766ae40de8e7ef)

Reinforcement learning turns outcomes into changes in model behavior

Han introduces reinforcement learning through an **agent**, an **environment**, an **action**, and a **reward**. In a game such as Pac-Man, movement changes the environment, collecting an item can produce a positive reward, and encountering an enemy can produce a negative one. For a single-turn language model task, the prompt functions as the state and the generated response—including its reasoning trace, if present—functions as the action. [16:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1001s)

A simple arithmetic problem illustrates how much judgment enters reward design. An exact answer can receive a positive score, an incorrect numerical answer can receive zero or partial credit based on its distance from the correct value, and an invalid answer type can receive a stronger penalty. Han reports that distance-based scoring helped mathematical learning in his experiments, while emphasizing that binary pass-fail scoring is easier to implement and often more practical when meaningful distance is difficult to define. [19:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1171s)

The optimization target is not merely a raw reward in isolation. Han explains **advantage** as the reward relative to an expected or average baseline: positive advantage indicates an above-average action, while negative advantage indicates a below-average one. In conventional approaches, a separate value model estimates that baseline from the current state, and the language model’s own token probabilities provide the probability information needed to update the policy. [56:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3401s)

03 [22:52 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1372s)

### PPO adds guardrails; GRPO replaces a learned baseline with grouped samples

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 4330 seconds](https://ai.engineer/api/talk-essay-media/b91a430691e48a5545055a0a9eb08237b4dbbd3c9db3814c9da0eea3f4eb8373)

PPO adds guardrails; GRPO replaces a learned baseline with grouped samples

Han describes **PPO** as a reinforcement learning optimization method involving a trainable generating policy, a fixed reference policy, and a separate value model. The reference policy represents the checkpoint the run started from, while the generating policy is updated during training. The value model estimates expected reward, but maintaining and training another large model adds substantial memory, compute, and potential estimation error. [22:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1372s)

The extra terms in PPO are presented as safeguards against unstable updates, overfitting, and **reward hacking**. A likelihood ratio compares the updated policy with the policy that generated an action; **clipping** limits excessively large changes; and a **KL divergence** term discourages the trained model from drifting too far from its starting checkpoint. Han stresses that these protections involve tradeoffs: restricting movement improves stability, but may also limit exploration of substantially different model behaviors. [1:09:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4146s)

**GRPO** removes the separate value model and estimates relative performance from multiple sampled answers to the same prompt. Han’s example generates several responses, scores each one, and uses the group’s mean and standard deviation to compute a normalized advantage; each prompt forms its own comparison group. When GRPO is paired with RLVR, a directly implemented reward function can also replace a learned reward model, reducing the number of heavyweight components required for training. [48:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2884s)

### How GRPO builds a group-relative training signal

**Single prompt** One question defines a comparison group.

**Sample responses** Generate several answers to the same question.

**Score answers** Apply a verifiable reward function to each response.

**Group statistics** Calculate the reward mean and standard deviation.

**Normalized advantage** Subtract the group mean and divide by standard deviation.

Multiple responses to one prompt are scored, normalized within their group, and used to favor stronger answers.

Read the diagram as text
- **Single prompt.** One question defines a comparison group.
- **Sample responses.** Generate several answers to the same question.
- **Score answers.** Apply a verifiable reward function to each response.
- **Group statistics.** Calculate the reward mean and standard deviation.
- **Normalized advantage.** Subtract the group mean and divide by standard deviation.
- **Favor better answers.** Increase high-scoring responses and reduce weaker ones.
- Single prompt → Sample responses: Generate multiple answers.
- Sample responses → Score answers: Score every response.
- Score answers → Group statistics: Compute group mean and deviation.
- Group statistics → Normalized advantage: Normalize each reward.
- Normalized advantage → Favor better answers: Prioritize stronger answers.

04 [1:30:35 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5435s)

### Reward engineering determines whether reinforcement learning teaches the intended task

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 7936 seconds](https://ai.engineer/api/talk-essay-media/82bebe140b4322be55e27f55048a75e765fd80a99eb2852557f3480ed876e4f9)

Reward engineering determines whether reinforcement learning teaches the intended task

Han repeatedly identifies the **reward function**, rather than the optimizer, as the difficult part of practical reinforcement learning. Mathematical answers can be checked directly, while code can be assessed through execution, imports, formatting, or other observable properties. More ambitious tasks expose the weakness of partial checks: a generated game might run and contain expected words or assets without actually being a good implementation of the requested game. [1:30:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5435s)

His notebook combines several reward components. A regular expression checks whether the model follows the requested reasoning-and-answer format; partial rewards recognize useful formatting progress before the full structure is correct; distance-based scoring gives higher marks to numerical answers closer to the target; and additional parsing handles formatted numbers. These examples show why reward shaping can help avoid an all-zero training signal, but also why each component must be tested to ensure that extraction and scoring work as intended. [2:09:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7743s)

Reward composition introduces additional judgment. If mathematical accuracy, code execution, and formatting are scored on different scales, their relative weights determine which behaviors training prioritizes. Han also warns that rewarding only a correct final answer does not establish that the intermediate reasoning was sound; likewise, an **LLM as a judge** can help evaluate subjective outputs such as summaries, but he cautions that repeatedly optimizing against another model’s judgments may eventually break down. [1:35:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5750s)

05 [1:23:41 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5021s)

### A practical GRPO run depends on priming, sampling diversity, and the right metrics

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 7707 seconds](https://ai.engineer/api/talk-essay-media/0d0871e6e2cb6f8a5a6eedc505fbc8d771f2999f8abc2524ac3a7bc6dc9001a1)

A practical GRPO run depends on priming, sampling diversity, and the right metrics

The demonstrated workflow uses **Qwen3**, **Unsloth**, **VLLM**, and **LoRA** to run a resource-constrained GRPO experiment. Han sets a maximum sequence length of 2,048 for the example, notes that larger values increase memory pressure, and explains that 4-bit loading can reduce memory requirements. LoRA limits training to added parameter-efficient weights, while sharing VLLM weights between inference and fine-tuning avoids maintaining separate full copies of the model. [1:59:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7190s)

Before reinforcement learning, the base-model demonstration uses a chat template and a small amount of supervised **priming** so that the model can produce recognizable conversational and reasoning formats. Han initially describes a dataset containing 7,000 rows, then clarifies that the actual run used only a much smaller subset, later identifying 118 rows. He also says an existing instruction-tuned model can bypass this additional priming stage altogether. [2:06:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7562s)

Sampling determines whether GRPO has meaningful alternatives to compare. Han recommends avoiding zero temperature, suggests temperatures around 1.0 to 1.2 in the notebook and discusses higher settings elsewhere, and pairs higher temperature with **min P** around 0.1 to control low-quality outputs. More generations per prompt improve coverage but increase memory and compute; gradient accumulation can reduce the memory burden of larger effective training workloads, although Han notes that the usual batch-size equivalence does not straightforwardly hold for GRPO. [1:23:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5021s)

The training example begins with negative rewards, occasionally discovers high-scoring outputs, and trends toward more positive results over time. Han says the run took two hours and 54 minutes on the demonstrated free Colab setup, but cautions against treating formatting rewards as evidence of real learning: the important metrics are the reward components that test whether answers are actually correct. His example contrasts a base model that produces irrelevant text for the square root of 101 with a trained output that supplies reasoning and an approximately stated numerical answer. [2:15:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8152s)

06 [2:31:38 ↗](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9098s)

### Dynamic quantization and compilation extend the same efficiency-first philosophy

![Selected presentation frame from [Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han at 9466 seconds](https://ai.engineer/api/talk-essay-media/4ef4bd7fa0bc6e21387ef1d0d22a6619ec011f857b0b67b54b7c584b0c7db52b)

Dynamic quantization and compilation extend the same efficiency-first philosophy

Han presents **dynamic quantization** as a selective compression strategy rather than a uniform reduction in numerical precision. He describes shrinking DeepSeek-R1 from approximately 730 GB to approximately 140 GB while acknowledging an accuracy tradeoff, and cites a Llama 4 Scout example in which a heavily quantized model remains close to a higher-precision result on the benchmark he discusses. His central claim is that some mixture-of-experts components can tolerate aggressive quantization, while attention layers, shared experts, and other sensitive components should retain higher precision. [2:31:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9098s)

The danger of indiscriminate quantization becomes clear in a vision-model example: applying 4-bit precision uniformly produces an incorrect image description, whereas preserving selected layers at higher precision restores the intended recognition behavior. Han recommends inspecting **activation quantization error** and **weight quantization error** to identify sensitive layers, because exhaustive testing of every possible layer combination would be prohibitively expensive. He also emphasizes that sensitivity patterns differ across models, including Qwen, Llama 3.2, and Pixtral. [2:34:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9247s)

Han further cautions that important weights are not necessarily the largest numerical outliers: a small value can still be critical to model behavior, making magnitude alone an unreliable guide to safe quantization. He discusses lower-precision formats including **FP4** and **MXFP4**, while framing predictions about future GPU speedups as his personal view rather than established fact. His final practical recommendation is to experiment with **Torch.compile**, which he says can improve training speed and memory usage in some cases, while acknowledging that results vary and that compiler settings require tuning. [2:36:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9378s)

### Selective quantization preserves sensitive model behavior

**Measure layer errors** Inspect activation and weight quantization errors.

**Identify sensitive layers** Error spikes reveal layers that should not be aggressively quantized.

**Preserve higher precision** Retain precision for attention, shared experts, or sensitive vision layers.

**Compress tolerant layers** Apply stronger quantization to suitable mixture-of-experts components.

**Smaller functional model** Selective precision can restore recognition lost under uniform 4-bit quantization.

Error measurements guide which layers remain higher precision while more tolerant components are compressed.

Read the diagram as text
- **Measure layer errors.** Inspect activation and weight quantization errors.
- **Identify sensitive layers.** Error spikes reveal layers that should not be aggressively quantized.
- **Preserve higher precision.** Retain precision for attention, shared experts, or sensitive vision layers.
- **Compress tolerant layers.** Apply stronger quantization to suitable mixture-of-experts components.
- **Smaller functional model.** Selective precision can restore recognition lost under uniform 4-bit quantization.
- Measure layer errors → Identify sensitive layers: Locate error spikes.
- Identify sensitive layers → Preserve higher precision: Keep vulnerable layers precise.
- Preserve higher precision → Compress tolerant layers: Quantize other components selectively.
- Compress tolerant layers → Smaller functional model: Reduce size while preserving behavior.

### Related talks

- [Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic](https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp) Mahesh Murag
- [Claude Agent SDK [Full Workshop] — Thariq Shihipar, Anthropic](https://ai.engineer/talks/TqC1qOfiVcQ-claude-agent-sdk-workshop) Thariq Shihipar
- [Building Effective AI Agents: When to Use Them and How to Build Them](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents) Barry Zhang

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=0s) [upbeat music] Hello, guys.

[0:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=15s) Hello, hello, hello. Yes, sorry for being a bit late. There's a lot of traffic, [laughs] but, um, hello. Um, welcome to AI Engineer World's Fair. Thanks for coming to my session.

[0:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=26s) Um, and yes, today we're gonna talk about the deep dive into RL, kernels, agents, and quantization. Um, you might know me or you might not know me, but I'm Daniel.

[0:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=36s) Uh, my brother is somewhere. Uh, yeah, somewhere. But yes, um, thanks for coming again. Oh, we also have stickers and other, like, random stuff later. Um, that's after the talk.

[0:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=47s) Um, so maybe you might know me, maybe you might not. Um, so we, um, on Twitter, we tweet a lot. Um, we did like a gradient accumulation bug fix last year.

[0:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=57s) Um, we introduced something called Async offloaded gradient checkpointing. Um, we also work with the Hugging Face, Google, Meta, Mistral teams to, like, fix bugs in, like, their open source models like Gemma, Llama, Mistral, Phi, and more.

[1:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=69s) Um, yeah, so like we... If you wanna follow on the latest [laughs] stuff of AI, better follow us. Um, we tweet about random stuff. Um, you might even know when next models might be released.

[1:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=79s) You know, we sometimes tell people approximately, um, so that might be very interesting. Um,

[1:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=85s) we also do, like, open source contributions to the entire open source ecosystem. For example, we contribute sometimes to llama.cpp. Um, we work with the Qwen team and Mistral on their releases.

[1:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=95s) Um, we also do like, you know, Phi-4 bug fixes, Llama-4 bug fixes, which increase accuracy by a bit. Um, so definitely, you know, utilize some of the new, new uploads that we do, um, which fix bugs all the time.

[1:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=108s) We just surpassed ten million monthly downloads on Hugging Face. Um, and yeah, we also have a GitHub package, um, with, with forty thousand GitHub stars. Um, and we do like...

[1:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=117s) Essentially, we make fine-tuning faster and reduce memory usage.

[2:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=121s) And yeah, that's the GitHub package. Definitely check that out. Um, there's like free Colab notebooks. I'm not sure many people know, but you have like free GPUs that Google offers.

[2:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=129s) You can just use them. Um, please use them more. Um, and Kaggle, if not many people know, have thirty hours for free of GPUs per week, right? And there's no restrictions on it.

[2:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=138s) You know, please utilize the free re- resources as much as possible. Um, yes, they won't be unhappy. Just use them all. [laughs] So yes, we have notebooks, so if you scroll down a bit on our GitHub pa- uh, page, there's like free notebooks, um, for C- Colab, Kaggle.

[2:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=152s) We do reasoning, um, continued pre-training, supervised fine-tuning, and other stuff.

[2:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=158s) We also upload models to our Hugging Face page. Um, for example, DeepSeek-R1-0528 released a few days ago. We upload 1.58-bit quants, which are like very small.

[2:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=167s) They retain most of the accuracy, um, so, like, these can run on your local device. Um, even if you have, like, very low V- VRAM or, like, a not very good GPU, um, it will still work.

[2:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=177s) And we will constantly upload models, so, like, sometimes people complain to us, you know, "Please stop uploading fixed models," you know, "It's kind of annoying." Um, but too bad, you know.

[3:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=185s) Unfortunately, models have bugs, so we do have to fix them immediately. You will see sometimes, for example, the accuracy can increase by ten percent. Um, sometimes, you know, the large model providers won't tell you that they uploaded a fix.

[3:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=197s) They're not gonna tell you. But, you know, be sure to download the latest models. You will get all the fixes.

[3:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=203s) Now today, let's start off from history, right? Does everyone remember Llama? Um,

[3:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=209s) although finally it got leaked, right? It was just a research paper, you know, Meta saying, "Oh, we trained Llama. Where's the weights?" You know, it's only research access, and then suddenly it got leaked, and it kind of just kind of spawned the entire open source movement.

[3:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=222s) Um, you know, some of the people who are the, who are the authors, you know, are not part of Meta anymore, but Llama is extremely important for the entire ecosystem, and it was like the beginning of open source, kind of, um, for large language models.

[3:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=235s) The most famous plot from the paper is this, right? So, like, you know, if you keep making the model train more, it just, the loss just keeps going down.

[4:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=243s) Um, well, the question is, will the loss keep going down? That's the question, right? So Llama One was only trained at one point four trillion tokens, right? So now, one point four trillion tokens is actually very less.

[4:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=254s) Um, most models are trained ten times more. Um, and you can also see from the trend that the bigger the model, the lower the loss, right? So seven billion is the blue line, um, and then sixty-five billion was, like, the red line, and you can see that, in general, as the model gets bigger, it, it gets smarter.

[4:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=267s) Um, the training loss, the numbers are correct, so you should see generally these numbers from around maybe a bit higher than one. Um, if you see training losses when you do fine-tuning of, like, eight, thirteen, thirty, definitely something's wrong.

[4:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=279s) Um, so you should get at least losses around two-ish, three-ish.

[4:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=283s) And so now, uh, now Google, um, you know, Google's new Gemma 3 models are trained on fourteen trillion tokens, right? Which is much more. Um, Llama 4 is trained on thirty trillion tokens, right?

[4:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=295s) So, like, literally, like, at least ten times more. Um, so Gemma is ten times more. Llama's, like, you know, thir- uh, thirty times more.

[5:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=304s) Oh, yes, I forgot. You can also access the slides via the QR code if you want. It's also on the docs as well. Um, so if you go to the docs, there will be a link to all the slides.

[5:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=311s) Um, I will probably post the slides anyways on Twitter and elsewhere so you can access them as well.

[5:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=320s) Also, if there are questions for people, like, you know, raise your hand, ask. I will essentially do intermission between, like, some parts, and I will ask people if you have questions.

[5:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=328s) Please ask. Um, last time the talk, many people asked questions. I will answer every single one, even if it's stupid. I don't care. Please ask. Um, sometimes I get stuff wrong, so yes, just ask questions.

[5:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=338s) Um, are there any questions? [laughs] I mean, I'm assuming no. Okay. Okay, let's go to the... Okay, I will s- okay. So I, I don't know if people have seen this plot, very famous from Maxime.

[5:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=350s) Um, he shows the open source versus closed source performance of popular benchmarks. I think that, uh, this is MMLU five-shot. Um, you can see the green line is open source models.

[5:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=359s) Um, and then the red line, or the orange line is like, you know, closed source models. Um, and you can see that, in general, the slope of the open source models is more dramatic than the closed source models.

[6:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=369s) And I would say, in general, that, you know, the open source models and closed source models, in terms of MMLU, they've kind of, like, reached the same. Accuracy, right?

[6:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=378s) So, like, you can see that ... Okay, this is already outdated, but in general, you see like Llama 3.1 405 billion kind of reached, you know, GPT-4o level. Um, so open source models definitely have caught up to closed source models.

[6:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=391s) However, there is a however. Um, recent, you know, like since September 2024, I would call this something called the o- open source drought. Um, no, no one wants to talk about it, but I will, right?

[6:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=402s) So like September 2024, o1 got released, o1 preview. And to be honest, the open source community was shocked, right? So, like, suddenly the capabilities diverged, right? So there's something called the MMLU plateau, where most models, the open source models and the closed source models, they kind of converged.

[6:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=417s) So the open source models was equivalent to the closed source models. But suddenly in 2024 September, you know, OpenAI released o1-preview, and it kind of shocked the entire community because the capability or intelligence kind of skyrocketed, right?

[7:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=430s) So like with reasoning, long reasoning traces, it just was a total change of mindset. Um, and for four months, the open source community kind of died internally because there was nothing ...

[7:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=441s) We can't replicate it. We don't know what to do. You know, do we do this? Do we do that? I don't know. Like, and so, like ... But then suddenly in 2025 January, DeepSeek-R1 came along, and they released R1, and that's when the entire world kind of changed their view, right?

[7:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=454s) So, like, you can in fact train open source models to be as powerful as o1 or o3 or whatever, right? So, like, that's, that was what I call the open source drought.

[7:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=464s) However, there was a previous drought even before that. Remember when ChatGPT got released in 2022 December, right? So, like, before even ChatGPT, most models were base models. Um, they were not really instruct fine-tuned that well, and so most large pre-trained models were actually useless, or they were terrible.

[8:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=480s) But then suddenly ChatGPT came along, and they did better, you know, reinforcement learning from human feedback, better instruction fine-tuning, better instruction following, and it really changed the world, right?

[8:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=490s) So, like, I think large lang- large language models were already here before 2022, right? It w- they were already there, but it was just ChatGPT which showed that if you have good data, right?

[8:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=500s) Good instructions, good answers, good supervised fine-tuning, um, and good reinforcement learning, you can actually make the model very useful. Um, and yes, again, open source had a delay, a very long delay, right?

[8:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=510s) Until, like, Llama 1, I guess. Um, and so always, I would say open source always tries to catch up to the closed source models. Um, the next question is, what is after reasoning?

[8:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=520s) Um, is there going to be something else? Um, I think that's a very good question. My personal take is it's going to be very hard. Um, I think reasoning was, like, the last, most ...

[8:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=529s) The DeepSeek R1 paper said that most likely the model already has these reasoning capabilities, and we just need to accentuate them. Um, and so, like, I'm not sure if there's going to be some other new, you know, like, step function where we get to, like, the next capability.

[9:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=543s) Um, but in my view, I think, like, every single time the closed source models will always do, like, a step function. Um, but who knows? Maybe, maybe now it will plateau forever.

[9:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=551s) I don't know. So that's like ... You have, like, you know, you have, like, long discussions about, you know, if AGI is gonna come or not, like, but who knows?

[9:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=557s) Um, the talk is not gonna be about that, but, um, yes. Next. Um, so I call the first jump the SFT or RR, um, RLHF jump, right? So, like, that's essentially if you do good supervised fine-tuning, you get this large jump in performance.

[9:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=570s) And then the second jump is called the RL jump, right? So, like, this essentially can increase performance dramatically if you employ second methodologies like RL, right? So, like, but the question is, like, what's the next jump?

[9:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=579s) Um, I don't know. So I'm not sure if you guys saw this picture before. Um, it's very widely known in the community about, you know, by Yann LeCun. He essentially showed this cake, um, and essentially unsupervised learning or, like, just pre-training in general, um, you know, is just a cake, not that good.

[9:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=597s) Um, and then supervised fine-tuning is kind of the icing on, on top of the cake, so, like, it's a bit better. Um, and then the reinforcement learning is the cherry, right?

[10:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=604s) So, like, I'm not sure people like the cherry, but, like, some people like the cherry. Um, and so, like, the goal is how can we get the cherry? Um, but the problem is there is so less data about this, right?

[10:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=613s) Reinforcement learning is, like, very, very, very less data. And so the problem is most mo- large model labs will train these large pre-trained models, and then they will iteratively refine it to make the model better through supervised learning, through reinforcement learning.

[10:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=627s) Interestingly enough, this slide was actually shared last year, very popular, but actually this was from 2016 September. Um [chuckles], so I had to dig this up on YouTube. And so Yann LeCun actually talked about this back in 2016, so literally nearly 10 years ago.

[10:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=641s) Um, I was like, "How can it ... Wait a second, that's 10 years ago." Uh, very long. Um, so this slide was actually very popular on Twitter. Uh, I, I think it was in November of last year, people kept tweeting about it.

[10:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=649s) I don't know. I saw this, I was, like, shocked. Um, but yes, so this encapsulates, like, the current AI, um, boom.

[10:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=658s) And so, like, firstly, like, when we talked about these large models, remember they started from a base model. Um, and so we call these training stages, right? So when you have a base model, um, you then convert it to a chat model, right?

[11:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=668s) So, like, for example, ChatGPT is not a base model. It is a instruct fine-tune model or, like, some sort of fine-tuned model from a base model. So actually, OpenAI does have a base model somewhere sitting in their server somewhere.

[11:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=679s) Um, they're probably not gonna serve it ever, but it is somewhere on the computers, and they essentially fine-tuned it to make ChatGPT 4. Um, Claude 4 has most likely a base model, and then they fine-tune it to become Opus, right?

[11:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=691s) So, like, Gemini also has a base model, and they convert it to Gemini 2.5 Pro. So this, this phase, when you convert a base model to a chat model, is the fine-tuning phase.

[11:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=700s) Um, and then the question is, like, you know, what do we do in the arrow, right? Like, you know, is it reinforcement learning? Is it supervised fine-tuning? Is it, like, some other special sauce?

[11:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=708s) I don't know. But, like, we essentially will discuss about these, um, topics. Um, any questions first?

[11:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=716s) Okay. So for example, in open source models, you might have seen Gemma 3 PT, um, Gemma 3 IT, Llama 4, Llama 4 instruct, Qwen 3 base, Qwen 3, um, Mistral Small base, Mistral Small instruct, Llama 2, Llama 2 chat, right?

[12:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=732s) These, like, terminologies. To be honest, I think the open source community should standardize a meth- like, terminologies, like instruct or chat or, you know, no, no, not even a word, like, you know, IT and PT.

[12:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=743s) Maybe they should, like, standardize it a bit. Um, but in general, if you see IT, it means instruct and instruction tuned. PT means pre-trained. Um, instruct just means, you know, instruction fine-tuned.

[12:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=753s) Qwen-3 just removed it entirely. It's just called Qwen-3. Um, and then the base model's called with a base. Um, and so like essentially these na- naming methodologies, um, if you see on Hugging Face, um, hopefully you will now know, recognize these different types of, um, models.

[12:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=769s) And so, generally what we say for like, you know, reinforcement learning and fine-tuning is I would say it's called re... Fine-tuning's everywhere. Um, you start off with pre-training, you then convert it into a supervised fine-tuning model via supervised fine-tuning, SFT.

[13:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=782s) It's called SFT. You also might hear like IFT, which is instruction fine-tuning. They're the same thing. Um, and then we call something post-training, the post-training phase. Um, but actually recently it actually kind of changed.

[13:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=792s) Um, so I don't know if you guys have been keeping up with the latest stuff, terminology. Um, I actually don't really like terminology anymore, but like we have something called pre-training, which is you take like all of Wikipedia, all of the web, you know, everything, all of the data you can ever see, shove it into the model,

[13:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=806s) predict the next word. That's called the pre-training s- uh, pre-training stage. We then have something called the mid training stage, um, which essentially gives you higher quality data. Like for example, you can weight Wikipedia more because it's high quality.

[13:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=818s) Um, you can essentially do long context extension as well. You shove this during the mid, mid pre-tra- uh, mid training stage. So if your context of your model is very short, you want to extend it to very long context.

[13:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=829s) You shove this during the mid-training stage. And then the second stage is the supervised fine-tuning stage where you wanna convert the model to a chat model. And then we have the post-training phase, which is like press- preference fine-tuning, DPO, RLHF, and stuff like that.

[14:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=843s) And then we have this new thing called reinforcement fine-tuning or RLVR. Uh, if no one knows what RLVR stands for, it stands for reinforcement learning with verifiable rewards. And this is like a new paradigm, um, not the same as preference fine-tuning or DPO, where we consider reward functions to make models much better.

[14:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=862s) Um, and so this is how I would v- envision like, you know, the whole training phases of models.

[14:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=871s) Another way to put it is we have some random initialization of the model, like some random weights of the model, right? So like seven billion parameters, literally random numbers, right?

[14:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=880s) Like GPT-4, GPT-4, I don't know, 1.4 trillion parameters, like just random numbers. And then somehow we move in the space, like the black line, right? So pretend this is like some high dimension of 1.4 trillion dimensional space, and then we somehow move in this space, and then we get the final model, right?

[14:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=894s) That's the green dot. The question is how do we move in this space to get to the final model? That's the question.

[15:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=901s) Most people, what they do is firstly you start from a random initialization. You do the pre-training phase, which is very long. You get to this dark blue dot, right?

[15:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=909s) That's called the pre-train model. And then you do some supervised fine-tuning, instruction fine-tuning to get the blue dot. And notice the line for the light blue line is very short because it is very short.

[15:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=919s) Right? There is not that much data for supervised fine-tuning. And then somehow we get the blue dot, and then we keep doing more iteration to get to the purple dot, which is through preference fine-tuning.

[15:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=929s) And then finally we get the g- the green dot, which is reinforcement learning via, you know, verifiable rewards, like, you know, o3 or o1. And so like the goal is somehow we have to move from the black dot to the green dot, and essentially all of large language models, all of AI is just an optimization problem, right?

[15:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=945s) So like how do we make this easier to get to the green dot? You could, you know, you could kind of theoretically guess, you could just... Why don't you just go from the green dot, uh, black dot to the green dot, like skipping all of the dumb phases?

[15:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=957s) You know, just skip it entirely. Yes, you could do that, but it's not gonna be very efficient. You're going to be waiting there for like, you know, I don't know, millennia.

[16:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=965s) Your loss is not gonna go down. So the tricks that we found in reinfor- um, AI is like you have to do these phases to get to your final green dot.

[16:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=973s) Um, there is like a new methodology where you can actually bypass this supervised fine-tuning stage and the preference fine-tuning stage and directly go to the green dot. There is a way, and that's the dark red line.

[16:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=983s) Um, I think DeepSeek, uh, DeepSeek-R1-Zero kind of like sh- showed that. You can use a pre-trained model, a base model, and directly do some reinforcement learning with, uh, verifiable rewards and just skip it entirely.

[16:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=993s) Um, so that's like a new paradigm that people wanna focus on. In my view, I think you should still do the light blue, the purple, and then the green.

[16:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1001s) I don't think so you should like directly skip over to the green. If you wanna waste resources, you can skip to the green. Um, but I don't think so large model labs wanna s- waste resources.

[16:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1010s) Um, hopefully not. So I, I don't know if people have seen this diagram, agents in the old sense. So like everyone keeps connecting agents with reinforcement learning. Okay, but like why?

[17:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1022s) Um, so in general, an agent is you have some sort of environment. You have like the agent doing something in the environment. You get like an action. You do the action, and then you get like some, some sort of, some sort of reward.

[17:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1033s) Um, and the reward is R. S is the state, so the current, what the environment currently looks like. Um, and then essentially RL tries to optimize this loop. You're trying to maximize the reward, um, giving some sort of action.

[17:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1046s) Um, and that's why like, you know, that's why RL and agents are kind of connected. Assume the agent is the lang- language model, right? So assume the agent is in fact the language model, and so this, the environment is kind of fishy.

[17:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1058s) Like, you know, it's, it's hard to say what exactly is the environment. It's more like the language model's inference space. That's the environment kind of. Um, but like pretend this was a game, right?

[17:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1068s) So like the agent was the computer. The environment is like Mario, for example. Right? And so like you're playing a Mario game automatically, and your goal is to win the game.

[17:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1077s) And so like the whole goal of RL is to maximize reward.

[18:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1083s) Another one is like Pac-Man, right? So like you have the yellow Pac-Man. Um, you can either go up, down, left, or right, right? So like up, down, left, or right.

[18:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1090s) That is the action. That's the A. The yellow... The, I think, I don't know, orange or something, yeah, the orange little things are like rewards, right? So like if you eat, if you eat a, you know, a yellow, a red, an orange dot, you will get positive reward, so R+.

[18:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1105s) Right? So like you have R+'s. If you eat a very big one, you'll get like very large reward. But if you encounter one of the enemies, you will get minus reward, right?

[18:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1113s) So like the que- the an- the question is how do we maximize the reward based on this environment?

[18:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1121s) For language models, there is a trick. The trick is this loop kind of changes, because we don't actually have a continuous loop. Um, the state does not actually change over time, right?

[18:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1132s) So like, for example, in a game, in a game, if you do an action, the whole state changes, right? The environment totally changes, and so you have to, like, continuously keep a history of the past steps.

[19:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1142s) But in language models, there is no history, right? So like if you do a prompt, "What is two plus two?" If you ask another question, "What is four plus four?"

[19:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1148s) It's, like, totally not relevant to your previous prompt. Okay, well, fine, it is kind of relevant, but you... Like, it's not directly correlated, and so, like, you can actually delete one of the lines, um, that's the next prompt.

[19:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1159s) You can delete it entirely. So for example, what is two plus two, right? So, like, essentially, you have all of these options. It could be zero, it could be one, it could be two, it could be infinity, it could be B, it could be D.

[19:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1170s) I don't know. It could be anything that you like. A symbol. And so the "what is two plus two" is the state. So, like, what is the question? That's the question, right?

[19:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1178s) So, like, the question. The reward... For example, if you choose the one ... If you choose four, your reward is plus one. If you choose anything else, your reward might be negative infinity, zero, whatever number you like.

[19:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1189s) You can come up with any number you like for reward. It doesn't have to be plus one. It can be plus 10. It can be plus 100. And you can do anything that you like.

[19:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1197s) Um, you can also do distance-based scoring. For example, is, you know, is choosing the number five better than zero? So that's a question. What, what do you guys think?

[20:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1208s) Is choosing the number five better than zero, or is it worse?

[20:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1212s) I think it's better.

[20:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1213s) Yes, okay, better. So what would you do for the reward then? Pretend the model outputs five for what is two plus two.

[20:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1220s) Something less than one.

[20:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1221s) Zero.

[20:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1222s) Zero? Someone said zero? Okay, zero is fine, because it's wrong. Yes. Like, if you... The answer five is wrong, so you should probably give a reward of zero. But is there a better answer?

[20:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1232s) Less than one.

[20:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1232s) Okay, yes, less than one. So, like, some sort of, like, maybe zero point eight. I don't know, right? So correct. So, like, you could do, like, the answer divided by the correct answer.

[20:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1240s) Right? So, like, if it's five, you divide it by four. You could do some sort of re... Okay, may- no, wait, that's wrong. It's five minus four divided by four.

[20:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1246s) Um, so, like, something, some reward like that. Um, pretend if you're... Pretend if the model says A, what is the reward?

[20:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1253s) Minus one.

[20:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1253s) Minus one? Okay. Or it could be minus 10, because that's very bad, right? So you, you should not output a letter. It should be some sort of number. So that's how you design reward functions, right?

[21:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1262s) You, you... We just design a reward function. Shove this into, you know, take your reward function. It's like just if statements. Shove this into a language model, fine-tuning phase, and there we go.

[21:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1271s) You have o3. Okay, well, you won't have o3, but you know what I mean. Um, essentially, o3 is a collection of all these reward functions, right? So, like, for example, this, "What is two plus two?"

[21:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1281s) Is one question. Remember, it doesn't have to be, "What is two plus two?" It is a general maths question. What is 10 plus 20? What is 10 times 200 divided by 10?

[21:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1290s) You know, whatever maths equation you ever want. And this function can take your question and convert it into a number. And o3 is just a collection of all of these reward functions.

[21:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1303s) And so the goal of RL is to make the good ones more good. You want the good rewards increase in value. So for example, the four, you want the four to appear more, but you want the three to decrease.

[21:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1315s) You know, you don't want the three to keep appearing in your answer, but you want the D and the B to be very, very, very heavily penalized. That's the goal of RL, right?

[22:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1323s) So, like, we don't actually have the answer, right? Okay, this, this question's very easy. What is two plus two? Obviously, it's four. Yes. Okay, that's very easy. But pretend you have some sort of complicated question, like, for example, how do I win the stock market?

[22:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1335s) For example, like, dumb, dumb thing. Okay. How do I win the stock market? You don't know what actions you're gonna take, right? Like, but the point is you have the result, right?

[22:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1342s) You have the result, like profit or loss. But the question is, we don't know how do we get to the good profit. And so the question is, how do we maximize good actions as much as possible and decrease bad actions as much as possible?

[22:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1354s) And that is RL. And so OpenAI released something called RLHF in, uh, ChatGPT, and they sh- oh, actually, I think it was InstructGPT. But anyways, for ChatGPT, they showed that you just need some training data, you need some data.

[22:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1369s) You interact with the agent, which is the language model. You then get some actions, which is your answer to the language model. You feed this into a reward model, and then you get some reward, and then you keep ite- you know, iteratively doing this step, and you'll finally get ChatGPT.

[23:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1385s) So remember, the tr- the base model you start with, so ChatGPT base, you convert this into ChatGPT 4 via this method.

[23:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1395s) To expand on a bit, if you guys have heard of PPO. Right, what is PPO? Um, essentially, PPO is just... You just expand the box for the agent, right?

[23:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1404s) So the language model is like an agent. You expand it, and there's just three models inside of it. Um, there is a generating policy, the reference policy, and then there's a value model.

[23:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1412s) Um, and that's all. It, it's not that special. Um, we will talk about each of these things separately, um, but PPO is just a optimization algorithm to make RLHF work better.

[23:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1425s) GRPO, which is the algorithm behind DeepSeek-R1, smartly deletes one of the fact, uh, deletes one of the things, the value model. It just gets rid of it. Um, now, why would you delete it?

[23:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1436s) We will talk about this, but the trick is, if you delete a model, the value model, you just save parameters. You save compute, and it's much more efficient, right?

[24:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1443s) Remember, each of these models is kind of like a large language model, right? So, like, you know, pretend you're generating... Your model is, like, already one point four trillion parameters.

[24:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1452s) What are you gonna do? Make another one point four trillion parameter model for the value model? So we just get rid of it, delete it, um, and that is GRPO.

[24:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1458s) That's the only difference between... Okay, well, there's other differences, but the biggest difference is we get rid of the value model. Any questions?

[24:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1467s) Yes.

[24:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1468s) Um, so you, you talked about negative reward.

[24:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1472s) Yes.

[24:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1472s) It's confusing because in pre-training, isn't... It's like, um, it's-

[24:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1477s) Probabilities?

[24:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1478s) Well, it's like negative rewards, right? And then... So I guess it's the... Why is the phrase reward used when it can be positive or negative?

[24:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1486s) Versus comparing it to pre-training where it's always negative

[24:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1491s) Do you mean pre-training as in, like, the negative log likelihood or, like, some prob- ... So the, when doing pre-training, the goal is to maximize probability

[24:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1498s) Yeah

[24:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1499s) So like, you know, you output a, some number from zero to one, the probability of the next word, and you want to maximize that. For RL, you want to maximize reward.

[25:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1508s) So if it's a negative reward, you still want to maximize that. So if it's negative one, you just want to make this negative one go away, and you wanna be positive, in the positive range.

[25:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1518s) But also rewards can actually be just negative, right? So for example, if your, your reward function can be negative 10 and negative one. The good one is negative one, the bad one is negative 10.

[25:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1528s) Your goal is to move towards negative one as much as possible, because your goal is to maximize it. So I would say the reward is a misnomer. You can just add 10 to everything, and then the, you know, the sc- it scales the numbers away.

[25:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1539s) Um, does that kinda make sense? Or ...

[25:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1541s) It does.

[25:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1541s) Okay.

[25:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1542s) It was a question of nomenclature, I think.

[25:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1543s) Okay.

[25:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1544s) Yeah.

[25:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1544s) Yeah. Most people, I would say, like, to be honest, they don't like negative rewards. Actually, in the RL space, people just like to do positive reward. I don't know, I like negative rewards.

[25:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1553s) Um, I, I feel like it's more ... For me, it's more intuitive. Um, yeah. Any other questions? Yeah, yeah.

[26:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1560s) So you've got your language model, and then you've got generating policy and reference policy-

[26:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1563s) Yes

[26:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1563s) ... right? What, what models are being used there? Is it the same as your language model, or is that another model?

[26:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1568s) Trick. Yes, very good question. There are some tricks that you can employ. Most people just make them at the same model. The reference model is, like, the beginning of the model.

[26:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1576s) The generating model is the model that you're updating. So, like, essentially the reference model is, like, the base model. Okay, that's probably not a good... Okay, fine. Just keep it as the base model.

[26:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1584s) The base model. The generating policy is actually the model where you update it. So, like, the model that you update the, the, the base model's update. So every single time you get a base model, you update one, update two, update three.

[26:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1595s) That is the generating policy. But we will talk about this. So it's, it's essentially the same model, but there is updates to the model. So the reference policy is the model that is not updated.

[26:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1606s) The generating policy is the model that is actually updated, and they're both the same model, so the, the language model. One of them's updated, the other one's not updated.

[26:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1613s) But we will talk about that. Um, y- yes.

[26:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1616s) So the actions, is it typically one token or is it more, uh, a series of tokens, like, uh, an actual full completion in a latent space? Or, like, how do you do it in, in context of-

[27:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1627s) That's a good question. In the Pac-Man case, the action will be a string of actions, right? So, like, you can go up, then down, then left or right. You know, some sort of, like, long history.

[27:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1635s) For, in the language model space, we just generally ... Th- this is called single turn and multi-turn. Generally speaking, currently, single turn is what most people do. It's just one action.

[27:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1646s) So the action will be, um, the action essentially is saying, "What is two plus two?" And the answer is four, and that is the action. The action is actually the inference space.

[27:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1655s) So, like, what is the actual chain of thought? That is the action. Um, and so, like, it's just one, though. But it is the total sum of the chain of thought.

[27:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1662s) So, like, if you have, like, what is two plus two? I think the answer is four. You know, let me do some working out, blah, blah, blah, blah, blah, blah, blah.

[27:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1668s) That is the entire thing. If ... Does that kinda make sense?

[27:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1671s) Yeah, it makes sense.

[27:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1672s) Okay. Yes.

[27:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1674s) Uh, the, there was a Claude conversation around how, like, to finish a poem's next line, it had to, like, think ahead to the last letter, to the last word to match the previous one.

[28:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1685s) Do you think, like, a reward focus versus next word completion allows you to do more think ahead, uh, inference?

[28:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1694s) Y- you could

[28:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1696s) ... really greedy when you're trying to, uh, understand the reward function instead of maximizing the next word

[28:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1704s) I think for pre-training specifically, there are research base, papers which show that actually pre-training doesn't just predict the next word. It does try to predict many words ahead. And so, like, yes, maybe reward mo- In reinforcement learning, you can see, you can accentu- it essentially accentuates a pre-training behavior.

[28:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1720s) So maybe this behavior already exists in the model, we just see it more often. So maybe I would say that,

[28:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1727s) I would say that the model itself, it already has this capability. We just want to make it more obvious. And so maybe the model already even knows how to do that.

[28:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1734s) It already knows it predicts 10 words ahead or 20 words ahead. It already knows how to do that. But we just wanna make it more obvious. I'm not sure if that answers.

[29:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1743s) I mean, would it be safe to say, like, so if it's a-

[29:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1745s) Yeah

[29:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1746s) ... poem generation, you want, like, every last word, every ... You want almost a circuit for the last word to match the previous line's last word.

[29:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1754s) Okay.

[29:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1754s) It's more likely to build that circuit with generative, uh, GRPO instead of, like, the classic ones which really rely on next 100 word predictions or next 500 word predictions.

[29:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1767s) I think for reinforcement learning specifically, yeah, I, I guess yes. Um, I think it essentially, your goal is to maximize the reward. And so, like, however, whatever way you try to get there, it's different from generally pre-training.

[29:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1779s) Pre-training's just maximizing next, the probability of the next word. But reinforcement learning is you're trying to maximize reward. The question is, how do you actually maximize the reward? Do you, like, do chain of thought?

[29:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1789s) Do you do, uh, what you describe, like thinking about the next, you know, in the future or something? I don't know. Like, I mean, the question is, like, what is the reward function actually doing?

[29:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1797s) I don't know. What is the language model actually doing? I don't know. Um, I don't know if that answers your question. Like, it's, to be ... Yeah.

[30:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1805s) Yeah.

[30:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1805s) Yes. Yeah.

[30:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1807s) Um, I was curious about when you were talking about, you know, the arithmetic, whether five is a better answer than, say, negative-

[30:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1812s) Yes

[30:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1812s) ... 100 or something-

[30:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1813s) Yes

[30:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1813s) ... for two plus two. And, like, given that there are these, like, closed circuits between all these different related, you know, mathematical functions you can do on numbers in space, like, whether it is, like, in the literature or in, like, the current state of the art-

[30:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1827s) Mm-hmm

[30:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1827s) ... better to train it so that a closer prediction is more accurate, or whether just saying, like, the right answer is right and everything else is wrong, which in some logical sense is true-

[30:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1835s) Mm-hmm

[30:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1835s) ... like, gen- tends to produce more performance-

[30:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1838s) Yes

[30:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1838s) ... in, in that space.

[30:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1840s) Yes, you're correct. You should have data which is, like, getting more accurate data. Uh, is that what you're trying to say? Like, you should have data which is, like, for example, what is two plus two?

[30:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1846s) You should get more data which is, like, four. It shouldn't be, like, five or 10 or minus 100.

[30:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1850s) Well, like, saying that t- fi- like, the pr- the practice

[30:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1855s) Yes

[30:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1855s) ... like, in general, is that what people do in previous studies?

[30:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1858s) Oh.

[30:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1858s) Do they tend to say like-

[30:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1859s) Yes

[30:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1859s) ... like when there is, like, exactly one correct answer and everything else in a mathematical sense is equally wrong because it's not that answer?

[31:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1865s) That is a good question. I don't know. Um, I think large model labs won't tell you exactly what they do. In our experiments, when you use our notebooks, we actually show that if you do distance based, so the closer your number is to the actual number, you will get better results.

[31:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1879s) But generally speaking, it's easier to just say, "Five is wrong." Just give it zero reward. Everything is zero, and then the good one is, like, one. It's actually much easier to do.

[31:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1888s) Um, for example, if you wanna do execution of code, how do you actually do distance-based scoring? Right? So like, if you ask it to create a Flappy Bird game, you just have to find an output.

[31:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1897s) But you don't actually know how to verify, like, you know, oh, is this Flappy Bird ga- game better than the previous Flappy Bird game? It's only in the mathematical sense you can, like, do distance-based scoring.

[31:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1906s) Um, I'm assuming large model labs, they probably do the zero one better. Like, the majority of them just do, like, yes or no, yes or no, binary. Um, but in our experiments, for math specifically, you should do distance-based scoring.

[31:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1918s) Um, it makes the model learn faster.

[32:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1920s) Thank you.

[32:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1921s) Yeah.

[32:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1922s) Uh, for verifiable domains like math, um, is it actually tenable... Because two plus two makes sense, but it's not gonna scale for, like, really large numbers or large multiplications.

[32:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1932s) Mm-hmm.

[32:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1933s) So are we gonna end up... Is the end game using tool use to calculate that, or the model could potentially be trained to solve that?

[32:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1941s) That is a good question. In the olden days, before this paradigm came along, we would think that you can just use a tool, like a calculator, to... You should actually...

[32:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1949s) I, I would say you should still use a calculator to calculate two plus two. Right? You should not use a language model. But with RL, you know, VR, the trick is we actually found that actually, wait a second, if you just do two plus two, or you do another question like ten times ten, or you do some

[32:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1961s) sort of complicated mathematical expression, you know, like the derivative of X squared or something, I don't know, like some random mathematical equation, it randomly learns to actually solve that equation without actually doing over-fitting.

[32:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1973s) And so, like, I would say that with RL, you can actually make the model actually learn how to do multiplication, how to do addition. So it's actually in the model.

[33:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1981s) Um, does that kinda make sense?

[33:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1983s) Yeah. Would we use this in production or it's-

[33:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1985s) Oh, yes, yeah. People use that in product- I... Okay, maybe don't use it in production [laughing]. You know, you're not sure if the answer is correct. Maybe it will say three plus three is seven.

[33:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1993s) Okay, I don't know. It's pop- it's possible. Right? So like, essentially... But it's getting better. Um, maybe in the future, all of mathematical equations can just be done by a, a model.

[33:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2003s) Um, I think in the... Maybe a few months ago, maybe like Septem- you know, before o1 got released, actually not even o1, a few months ago, people would still say, "Use a calculator," you know, like some sort of tool calling.

[33:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2014s) Yes, you should probably still do it. Um, but imagine, you know, as time goes on, as models get better and better and better in terms of, like, training data, just, just for the maths equation, you know, two plus two, um, imagine in the limit as we get all of the world's data for just this maths question, right?

[33:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2028s) Two plus two, four plus four, ten times ten, or whatever, it should, in theory, solve them all. In theory. Um, yes, the... It's always in theory. Um, but yes, you don't need the tool calling.

[33:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2038s) It's not necessary. Um, yeah. Y- Y- Yes.

[34:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2042s) My question's about the reward model. In practice, are people using large language models as a reward model?

[34:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2047s) Good question.

[34:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2048s) For inverse reinforcement learning, or is it hand rolled or-

[34:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2051s) Yes, I ac-

[34:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2052s) ... reliable solver?

[34:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2053s) Good question. Oh, I was gonna go in the next, next slides we'll be talking about that. Um, y- yes.

[34:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2059s) How does this change with, uh, multi-turn?

[34:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2062s) Multi-turn? W-

[34:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2063s) How does this, how does it... Does this change with multi-turn? I mean, you showed just a single turn, right? So in a multi-turn, you can sort of loop out like a tree in

[34:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2072s) Yes.

[34:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2073s) How does this-

[34:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2073s) You could do multi-turn. It's a bit more complicated. Um, you just imagine... There are tricks you can do. You imagine that your current step is good. Imagine it, and then you just continue doing inference.

[34:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2084s) You, you append, like, your next question. Like, for example, "How am I gonna... What is two plus two?" You say, "Okay, let me think about this question. What is two plus two?

[34:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2093s) Blah, blah, blah, blah, blah, blah, blah, blah, blah. The answer is four." And then the question is, what is your next question? Maybe the user interacts with it and says, "Okay, I, I don't think your question's correct.

[35:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2102s) Oh, I don't think your answer is correct." And then the model says, "Oh, okay, let me rethink about this. Blah, blah, blah, blah, blah, blah, blah. I still think the answer is four."

[35:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2108s) Um, so you could chain this all together and shove it into the, you know, the whole RL step. You could do that. Um, it's a bit more complicated. I think the diagram will be a little bit more different.

[35:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2117s) Um, yeah.

[35:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2118s) Yeah, I guess a follow-up to that, to that would be, um, do you, do, do you assume, like, a, a loop is a single turn, or a loop is a lot of turns, and then you only give a reward at the end?

[35:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2129s) Or you give, like, sub-rewards or-

[35:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2131s) Very good question. So there is... In the DeepSeek-R1 paper, you could do sub-rewards, or you could just do the reward at the very end. I think sub-rewards might actually do better in general, but the question is sub-rewards is very hard to calculate.

[35:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2143s) You would rather just wait, you know, all until the very, very end and just give a reward. That's probably the easiest. So it's more about efficiency. It's all... To be honest, all of AI is about efficiency.

[35:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2153s) What is more efficient? What is more... It's all optimization. Um, so the answer is, like, I would suggest people just to, like, shove a reward at the very end.

[36:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2161s) Um, uh, yes.

[36:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2162s) Once you give your reward signal, is it just the REINFORCE algorithm with the gradients to go back the weights?

[36:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2168s) We will talk about that, yes.

[36:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2169s) Okay.

[36:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2169s) Yes. Mostly, yes. Correct.

[36:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2172s) REINFORCE.

[36:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2172s) Yes. So we will talk about REINFORCE. We'll talk about PPO, GRPO, and stuff like that. Um, y- yes.

[36:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2176s) You mentioned with the slide with the squiggly lines that using RLVR, uh, you're all, like, to skip the intermediate steps is-

[36:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2183s) Yes

[36:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2183s) ... a waste of resources. Can you just talk about, like, why it's a waste of resources and, like, how you would choose to use, like, more resources?

[36:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2188s) This one?

[36:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2189s) Yeah.

[36:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2190s) The problem is, if you skip from pre-training to the RLVA st- uh, RLVR stage, it's relatively hard because your model doesn't actually know how to do instructions, right? So like, you have this base model.

[36:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2201s) You ask the question to the base model, "What is two plus two?" It's not gonna say, "I think the answer is four." It might... You might be lucky, somewhere in your pre-training data, somewhere on the web, someone asked this question, "What is two plus two?"

[36:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2213s) And then, you know, the qu- the answer was like, "Oh, the answer is four." But you have to be lucky. Um, so like- So the problem of this is the whole trick of SFT is you wanna force the model to answer what is two plus two in an instruction way, right?

[37:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2228s) So, like, it will tell the model what is two plus two. You want it to say the answer is four. You don't want it to, like, blabber on and, like, regurgitate...

[37:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2235s) Like, get some Wikipedia article and shove it as the output. So the whole point of SFT, preference fine-tuning, and stuff like that is to make the model forced to make a more optimal, to, like, output conversation style.

[37:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2247s) Um, if you wanna skip, it's also fine.

[37:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2250s) It's just not efficient, um, because, like, you, you could do this. Um, I'm assuming large model labs are trying to do this. Um, so it's not like a you should or you shouldn't.

[37:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2258s) They are trying. Um, does that-

[37:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2261s) Yeah.

[37:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2261s) Okay. Any... Are there... Yes.

[37:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2264s) Yeah, I have a question about a couple of places. One question is that is this RLVR, is it a online policy optimizer or offline? Basically, does the reference model change after each block of spaces?

[37:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2278s) The reference model does not change. So the reference model is just a model that you didn't train. Um, it's like the... It's like the, it's like the base model or, like, the SFT.

[38:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2285s) Whatever checkpoint you started with, it doesn't change. You could change it. I think that'll be too expensive though. I think if you change it, that'll be more complicated. Remember, all of [laughs] AI is about optimization and efficiency, so I feel like you, you don't have to.

[38:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2299s) You could. I, I don't know if there are papers talking about it though. Um, maybe OpenAI does it. I don't know. Um...

[38:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2305s) So, so then the other question is that

[38:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2307s) do we need less, uh, examples of, you know, training data for, you know, any of this RLVR-

[38:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2316s) Mm-hmm

[38:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2316s) ... compared to, like, weak pre-training and anything, you know, compared to SFT. Do we, do we need less training data or what do you think?

[38:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2324s) So the trick of RL is you just need a reward function. You need to make that. And you don't need data. You don't need the answer of the data.

[38:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2333s) Oh, actually, you do need the answer. You don't need the chain of thought. You just need lots of questions, like what is two plus two? What is four plus four?

[38:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2339s) Remember, you can actually automatically generate this, right? So, like-

[39:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2341s) The number of samples. Like, do you need less number of samples compared to SFT?

[39:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2345s) You should do as much as possible. You... Most large language models, I think for, like, you know, o3 or o1, I don't know what is the percentage of compute.

[39:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2352s) Maybe they spend, like, five percent or less. But the goal is what happens if you spend double the compute just on RL, right? So, like, previously, if you do fourteen trillion tokens on pre-training, make RL fourteen trillion tokens, and then the goal of large, large labs is to just do that.

[39:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2368s) So currently, it's very less, but over time it will increase. Yeah.

[39:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2374s) But, but compared to, like, SFT, you know, like they're saying here, the number of samples will be much lesser, right?

[39:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2380s) Currently, yes.

[39:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2381s) Because, because it's expensive. Like, we need, like, big models.

[39:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2385s) Correct. It's expensive. But over time, I think, like, maybe by, I don't know, next year or, like, this year, large model labs, their goal is to do this phase the most.

[39:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2394s) That's their goal. Because remember, you can automatically generate questions now. What is two plus two? What is two, two times two? What is ten divided by ten? I don't know.

[40:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2402s) Generate as many math questions as you like. But remember, you can also generate, you know, like, coding questions. You can generate any questions that you like, or you can use the supervised fine-tuning data itself for the RL step.

[40:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2413s) You can do that as well. Um, does that kind of make sense? Okay. Any... Okay.

[40:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2419s) How do you protect the SFT from being, like, screwed up by-

[40:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2423s) Oh, good que- yes. We will talk about that

[40:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2424s) ... say, like, you have two plus two equals four.

[40:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2426s) Mm-hmm.

[40:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2426s) Five minus one is also a good answer. Two plus two equals five.

[40:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2429s) Correct.

[40:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2430s) But I don't want more equations. I want the answer.

[40:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2432s) Very good.

[40:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2433s) So is there, like, techniques to make sure that we're not violating our instructions to be concise?

[40:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2437s) Yes. We will also talk about that.

[40:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2438s) Okay.

[40:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2439s) Um, clipping and stuff like that, yes. Yes.

[40:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2442s) Is there any research that's been done on how, um, I guess RL specifically, but maybe training more generally affects specific circuits in the model? So, um, for example, you know, there's a circuit that, like, says two plus two is four.

[40:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2456s) Mm-hmm.

[40:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2456s) It just knows that.

[40:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2457s) Yes.

[40:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2457s) But can you incent... Is there anything that's, like, incentivizing the model to, like, learn addition, the concept generally?

[41:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2466s) You-- That is a very good question. I don't know. I think that's, like, the, during the pre-training phase. Essentially somewhere, somewhere in the internet, someone wrote what is two plus two somewhere, and then somehow maybe someone did a formulation, like, you know, some sort of derivation of, like, what is two plus...

[41:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2481s) Okay, prob- I don't think anyone has done... Uh, pretend there is some derivation of, like, some complicated math equation, and so the model somehow learnt to predict all of th- that entire trace.

[41:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2491s) And if it keeps seeing this, it would, like, accentuate the fact, "Oh, okay, I've seen this before. Let's make this even more, um, more prevalent in the model." So somewhere in the model, it has learnt two plus two is equal to four somewhere.

[41:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2503s) Yes. Uh, I, I guess what I'm saying is, s-s-so we, we can use, like, the RL stuff specifically. Um, you're saying that if you get, like, super bad reward or super small or super good reward, um, you can-

[41:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2516s) You're weighting it

[41:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2517s) ... you can kind of poke the model into a certain direction.

[41:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2519s) Correct. So there is actually two schools of thought. The first one is the model already has this knowledge, right? It already knows what is two plus two, and you're just...

[42:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2528s) RL just tries to, like, maximize what... If it sees two plus two is equal to four, it tries to weight this factor more, weight this circuit in the model more.

[42:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2538s) So the model already learns, learns. But then the second school of thought is like, okay, maybe the model doesn't know actually, and RL actually learns a new thing. Um, I'm more in the first one.

[42:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2547s) The model probably already learns.

[42:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2548s) Yeah.

[42:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2548s) It already knows it, and we're just maximizing the... You're just trying to make it more accentuated. Um...

[42:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2554s) Exactly. So the extension of my question is basically, I want... I'm wondering if you can steer, or, or maybe there's like research of this, that you can steer the model away from the two plus two circuit to the always do the, like, do addition circuit, if that makes sense.

[42:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2570s) You mean, like, just do addition?

[42:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2572s) Yes.

[42:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2572s) You could. I guess what you could do is, like, get the language model, see which weights are changed during the RL phase, which weights are changed, and you just give it what is two plus two?

[43:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2581s) What is two plus two? What is two plus two? You just keep doing this question, and you can see which of the weights are changing, and essentially you can extract this from the model.

[43:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2588s) You could I don't know if there's research about this, but I'm just making s-- I'm just making stuff up on the spot. You could do that, if that makes sense.

[43:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2595s) Uh, maybe that's a research question someone should do, research paper.

[43:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2599s) A-any other... Yes.

[43:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2601s) If you go back to GRPO slide, like, uh, more and more in here, what about, uh, basically quality network, uh, that they save, you know, money in compute by just making equal solutions that they don't know, like you have to answer exactly four in your scenario for R1, right?

[43:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2621s) That's one of the optimization-

[43:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2623s) Yes, we will also talk about that. Yes, yes. Yes. Okay. N- I- I-

[43:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2627s) Two more questions.

[43:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2628s) O-okay, yeah, sorry.

[43:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2629s) Do we expect usually changes, the RL changes all the parameters in the model, or is it, like, more targeted, like this set of RL would be this set of, like, targeted parameters, um, as, as a subset?

[44:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2643s) You, you could. There's like two... Large model labs will most likely change all of the parameters. Every single parameter is changed. Um, but there are papers which show that actually not all of the parameters are actually changing that much.

[44:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2654s) Some of them are changed by, like, zero. Like, the majority of updates to the model is, like, zero, and only some very small updates to the model are seen.

[44:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2661s) And so that's kind of the circuit idea where, like, the model already knows how to do whatever question you give it. You just-- Most of the updates are, like, zero.

[44:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2669s) Um-

[44:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2669s) Is there any literature saying which one is better? Does it-- Is it better to aim for changing all the parameters versus a subset?

[44:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2675s) You can also do, like, LoRA, you know, parameter efficient fine-tuning. You can do other things. You don't have to fine-tune every single thing. Um, but I think majority of large language model labs, they just do everything.

[44:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2687s) Um, otherwise, this, again, becomes a optimization problem. You know, what do we-- which layer do we select, and stuff like that. So it gets more complicated. But yes, you could do parameter efficient fine-tuning.

[44:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2696s) Actually, we're gonna share a notebook for that. So you can actually do it on your own computer. Um, yeah. There was... Yes, one more question. One more. Yes.

[45:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2704s) Uh, yes. I wanted to add a side note about the model steering. It's called model abliteration.

[45:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2710s) Oh, okay.

[45:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2711s) You can steer a model towards a specific output that you want it, uh, to find that. But I also-- My question was, I wanted to, I guess, highlight what you said about the model can build capabilities outside of what it was pre-trained on.

[45:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2723s) For example, uh, there was a paper from Google Research that talked about how the KL divergence constraint, for example, limits the capabilities that can be learned by the model, and you can only have the previous priors of the model that pre-trained.

[45:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2735s) I did some experimentation with small language models and found that to be true.

[45:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2740s) Mm-hmm.

[45:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2740s) For example, I found that when performing o1 reasoning, it limits my sequence. So I wanna, I wanted to understand what are the implications for, for example, working with smaller language models?

[45:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2750s) How important is this base model? And I guess, how can we work towards that kind of not make RL, uh, leading to this solution?

[45:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2758s) Good question. For the KL divergence term, do you mean, like, removing it? Would that make it better?

[46:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2764s) Oh, I was saying, uh, the KL divergence term... Well, I, I guess they removed it in the GRPO paper, um, because they found it didn't have an effect on the end result.

[46:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2772s) But-

[46:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2773s) Because the whole point of the KL divergence term is to, like, not make it too stray away from the supervised model.

[46:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2778s) Reference-

[46:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2779s) Okay. Maybe I'm not kept up to date with ref-- with research papers. But anyways, I... So your q-- your point was like, if we remove the KL term, it will be better, it learns new capabilities?

[46:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2790s) Well, it was more... No, it was more, uh, there was some-- There was, like, a proof paper-

[46:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2795s) Mm-hmm

[46:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2795s) ... that described you can't build additional capabilities than what you had previously built in the model, almost your point about amplification capabilities.

[46:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2804s) Mm-hmm.

[46:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2804s) So I wanted, I wanted to understand what are the implications of that, and how can we prevent RL from being, uh, akin to distribution, for example? Or, or how can we kind of...

[46:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2814s) It's almost like the essence of your talk, but I guess understanding how can we build on top of that.

[47:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2822s) Do you mean, like, do you want to have more capabilities into the model?

[47:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2826s) Yeah. So how, how can... Are there, are there strategies you thought of for-

[47:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2829s) Uh, strategies? [laughs] Hard to say. I'm assuming the large model labs will probably know strategies. Uh, we will show, like... I, I will show examples of how to, like, make RL better, like how to, like, reach higher reward faster.

[47:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2844s) I'm not sure about new capabilities. It's actually very hard. It's actually very, very, very, very hard to es- elicit new capabilities in the model. Um, the question is, like, is this new or not new?

[47:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2855s) I think that's the question. Like, is this actually part of the model or not part of the model? Um, and most research papers are, like, hand-wavy. They say, "Oh, most updates are sparse."

[47:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2865s) You know, like, so most likely it's not, you know, new capabilities. But what happens if, you know, one year later, all of the model updates are, like, not sparse?

[47:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2874s) Is this considered new capability? I don't know. Like, you know, th-those are the questions. It's more like... I don't know if that answers your question. I probably didn't answer your question, but...

[48:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2883s) No worries. Uh-

[48:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2884s) Maybe we-- Maybe the other parts of the talk maybe might answer some part. Um, yeah, okay. I will keep going on. More questions later. Um,

[48:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2892s) okay. So, like, the reward model, right, was actually a language model that-- or, like, some sort of model, some neural network, some AI model that predicts the reward. In RLVR, we delete this entirely, and we just call it the reward function.

[48:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2906s) So, like, the ground truth reward, you know, if it's correct, you plus one. If it's bad, it's just zero, right? So you essentially delete another part. GRPO essentially deletes another part, right?

[48:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2915s) So, like, you remove... Remember, GRPO, you delete the value model, get-- totally remove it, and then you delete the reward model, and it's just a reward function.

[48:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2924s) And yes, as a reward model, you could use LLM as a judge. So you could ask a language model itself to say, "Is the answer good or bad?" You could do that.

[48:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2933s) You could do regular expression check. You know, like, is the formatting of the answer good or bad? Is the maths equation good or bad? You know, is the final output good or bad?

[49:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2943s) You can do distance scoring, stuff like that. You can also execute the Python code, and then you can see if it actually executed, right? So, like, is there, like, import errors or, like, format errors or, like, some sort of Python error?

[49:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2954s) And you can use this as a reward And so this blue box, the reward, can be anything that you like. It just needs to output a number, you know, minus one, plus one, I don't know.

[49:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2965s) It just has to be a number. In fact, you can make a dumb reward, just everything, it just does random. You know, plus one fifty percent of the time, minus one fifty percent of the time, I don't know.

[49:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2974s) And confusingly, a paper recently showed that actually random rewards works. Um [chuckles] so like, yes, go ahead. You can try it. Um. [laughs]

[49:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2984s) But also, why... Did someone say why? Um-

[49:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2987s) Yeah. Why?

[49:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2988s) Probably read the paper. [laughs] [laughs] But, but, why? To be honest, actually, I think the paper might be a bit...

[49:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2994s) There was an-

[49:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=2995s) I don't actually believe it. There was a... Yes, there was an update showing that actually this was wrong. Um, that actually it's because the model, they don't-- The benchmarks are incorrect.

[50:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3004s) So when you say that you actually increase accuracy, like from twenty percent to fifty percent, but actually the model itself was already fifty percent, they just didn't check the accuracy of the correct model before.

[50:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3014s) Um, so there was a recent rebuttal to those types of papers. Um, but you know, interesting results. Um,

[50:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3022s) yeah. [laughs] I don't know. [laughs] Okay, so remember in RL the goal is you don't know the best action to take in the space, right? When you're doing Pac-Man, I don't know if going left, right, up, or down is the best.

[50:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3037s) I don't know. But at the very, very, very end, you will either d- you know, win or like, you know, get some reward, or you will die. Yes. Um, but the goal of RL is to maximize the best action you can ever take, right?

[50:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3050s) So like what is a better action than all of the other bad actions? So RL just tries to maximize the best-- well, not the best action, the better action.

[50:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3059s) Normal pre-training, you already know what is the best answer. It's like you already know what is the next word, right? You-- If you wanna predict, you know, "Hello, my name is Daniel," you already know the next word is gonna be Daniel, right?

[51:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3069s) So you already know it. But RL, you don't know in advance what is the actual correct reward. Um, so you c- the only thing you can do in RL is to maximize the, you know, one of the better options.

[51:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3081s) And so yes, okay, now more maths. Um, the goal is to maximize this equation. Um, that's the goal of RL.

[51:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3091s) So what is this equation? The J is like the total gradient. Um, well, actually it's, it's more like the, it's more like we wanna maximize this. It's not actually the total gradient.

[51:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3101s) Okay, maybe I misread that. [laughs] Anyways, pretend I didn't write that. Um, the-- We wanna calculate the gradient with respect to the policy language model, and the action is given a state, and the R is a reward.

[51:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3115s) If you wanna write this down in like English, it's like we wanna take the derivative of the log probability of the action given the state times the reward. Now, I don't know if you guys understand what that means, but I did like a example.

[52:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3128s) Um, Pac-Man case, okay? So you are Pac-Man. The red is your enemy. You don't wanna go there, right? So like you definitely don't wanna go to the red thing, right?

[52:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3136s) But you wanna eat the two gray dots, right? So that's-- Remember, you can only go up, down, left, or right, right? You only have four actions. Remember, the action space is just up, down, left, or right.

[52:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3147s) So if you do rewards, I just randomly made some rewards up. If you go to the red thing, you will get minus ten reward. Or actually it should be minus infinity, you die.

[52:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3155s) But anyways, minus ten. If you eat the gray dots, you get plus one or plus one. And if you go up, it's just zero reward. There's nothing there.

[52:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3163s) Now, when you get this language model or like some sort of model, it has to tell you what is the next action, right? It tells you what to do to the, the next action.

[52:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3172s) For now, we will just assign every single action up, down, left, or right as one quarter probability. Right? So like you go up twenty-five percent of the time, left twenty-five percent of the time, and so on.

[53:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3183s) So these are your numbers, right? This is the entire state.

[53:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3186s) So the goal of RL is you want to do that red, going towards, um, the right. You want to do this-- You wanna go towards the right less. You wanna do a much less, right?

[53:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3196s) So like you wanna push the probability of the zero point two five of the right much less. And you wanna go bot- like, you know, down and left much more.

[53:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3206s) Right? So you wanna push the probabilities much more. And the top are not really that important. And so RL essentially, your, your goal is to avoid doing the bad thing, and you wanna do the good thing much more.

[53:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3217s) That's kind of RL. If you convert this into a table, right, you have the probability of the action given the state. Right? Remember up, down, left, or right, we just assigned twenty-five percent chance.

[53:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3229s) Right? Just, just pretend twenty-five percent chance. The reward which we can calculate, right? We calculated it. We calculated the reward. We just made some numbers up, right, as zero, one, one, and minus ten.

[54:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3241s) The probability times the reward, we get some numbers, right? So like zero, zero point two five, zero point two five, minus two point five. And then if you take the log of the probability times the reward, you get some number.

[54:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3251s) Right? So like zero, minus zero point six, minus zero point six, and six point zero two. So from this table, does anyone know which row do we want to maximize?

[54:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3261s) What is the goal-- like, what do we wanna maximize?

[54:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3265s) Which row?

[54:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3268s) Bottom. Bottom.

[54:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3270s) You want to maximize the bottom row? What is the reward of the bottom row?

[54:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3275s) You wanna minimize it.

[54:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3276s) Correct. You wanna minimize the bottom row. Remember, the reward is minus ten. We do not want to maximize the last row, because the last row is the worst. And so that means the six point zero two, we want to actually decrease this number dramatically, right?

[54:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3286s) That's way too large. We want to decrease it. The other rows we want to maximize. And so the goal is, okay, we just take the sum of all of that, right?

[54:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3294s) We take the sum of the four numbers, and it's four point eight.

[54:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3299s) And so remember, okay, let's try, right? So like by hand, by hand we shall... Remember the right, remember all the probabilities are one quarter, zero point two five. By hand we shall do the bad action even more, right?

[55:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3312s) We'll actually do the worst thing. What happens to the... What happens, right? So like the reward, the probability times the reward is now minus four. It used to be minus two point five.

[55:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3321s) And so the reward, the log probability times the reward, the sum actually decreased. Right? It decreased to 2.58. Before it was 4.81.

[55:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3331s) Is 2.58 smaller or bigger than 4.81?

[55:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3335s) Mm-hmm.

[55:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3336s) Obviously smaller, so actually this is worse. You should do, not do this, right? This is actually bad. Remember the goal is to maximize, maximize this equation. Maximize it, right?

[55:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3346s) Maximize. And so 4.81 is actually better. The original state is actually better than the 2.58. So this, the thing that we just did is worse. So do not do this.

[55:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3358s) However, let's do the right thing less, right? Let's not go to the right and actually maximize the rest.

[56:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3365s) You shall see that if you do the log probability times the reward, sum them all, you will get 8.9, which is a larger number. And so the goal is to maximize this as much as possible.

[56:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3375s) You could say, "Wait, wait, we know the answer," right? You should go towards the right. Just make this 100% probability. Let's just, you know, and you'll have an infinite reward.

[56:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3384s) Okay, okay, not infinite, but you'll get maximum reward, right? Why don't we just do that?

[56:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3389s) But you should not do that because you're actually forced-- If you do this, your model will be like learn, "Oh, okay, let's just keep going right. Let's keep going right," and it just gets stuck, and it just becomes very bad for optimization.

[56:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3401s) So definitely don't do that. Now there is someone who's, who talked about REINFORCE. Um, we don't just multiply the reward, right? Remember this equation we did. Where is it?

[56:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3412s) The probability of the action given the state times the reward. We don't actually multiply the reward. We should not do that. Um, you actually multiply by something called the advantage.

[57:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3421s) Um, and what is the advantage? The advantage is a reward minus the average reward, the base reward. So you shouldn't actually just see you want to maximize reward. You want to actually maximize the reward, but also looking at the average reward across the entire model.

[57:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3438s) So it's called the baseline. And so this B, this baseline model, is what is the value function, the value model. Remember GRPO deletes the value model? This was the value model, and this value model essentially estimates what is the average reward if we just see the current state.

[57:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3455s) It does not take in-- It does not look at like, you know, what is the next, uh, next step. It does not look at, you know, what is the next action.

[57:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3461s) It just takes a snapshot of what you're currently-- So essentially it looks at this, it looks at this, and just guesses what is reward, right? It doesn't-- You're, you're not supposed to give it the rewards.

[57:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3472s) You're not supposed to give it minus ten, plus one, plus one or zero. It just looks at the current state and produces a number, and this number is called the average reward.

[58:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3483s) And so the goal is now we don't actually want to maximize this, you know, just the reward. We want to maximize the advantage as well. Um, so like we multiply all this together and the goal is we want to maximize this new equation.

[58:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3495s) Does anyone have any questions? There's lots of maths, but questions? Yeah. Yes.

[58:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3500s) So in terms of probability, how do you-- Is the large language model emitting an estimated probability, or this is a known probability of all the possible states? But how do you get that in practice in, in the normal world-

[58:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3512s) So large-

[58:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3512s) It's not a game

[58:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3513s) So a model, a large language model predicts the next word. So for example, you take the entire Wikipedia, and then you like chunk it into small little tokens, and then the output is just what is the next word.

[58:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3524s) So for example, my name is Daniel, but it could also be my name is Michael, my name is Bob, my name is whatever, whatever, right? You have all of these probabilities for every single word in the entire language possible, like one hundred and twenty-eight thousand words.

[58:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3535s) You assign a probability for every single one.

[58:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3538s) And so it's-

[58:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3538s) So the probability is based on the token.

[59:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3540s) Yes, correct.

[59:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3540s) But they'll be... Okay.

[59:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3542s) The trick of this for language models is you can utilize the probabilities directly.

[59:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3546s) Right.

[59:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3546s) That's the trick, and so like that essentially makes everything easier.

[59:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3551s) An-any other question?

[59:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3553s) Yeah.

[59:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3553s) Yes.

[59:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3554s) So it's kind of the intuition behind this, you're kind of almost like normalizing the gradient to kind of give it a little perspective [inaudible].

[59:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3561s) Yes. Yes. Yes, correct. Correct. Y-yes.

[59:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3566s) What about multimodal models? Uh-

[59:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3569s) Oh.

[59:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3569s) They have, uh, uh, one model that is not only based on text, but it can be also based on vision.

[59:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3575s) Multimodal models. Do you mean like doing RL multimodal models? Oh, that is more harder. I would say you, you could, you could look at the Sudoku puzzle, just convert the text model into a vision, just cheat.

[59:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3589s) I guess you could do that. You could like say, oh, you know, I guess you could give it the Pac-Man, you know, give, give it the Pac-Man thing and tell the model, "What should I do next?"

[59:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3599s) You, you could. I mean, vision, it's, it's kind of the same thing, but it's more--

[1:00:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3604s) I-- Does o3 do vision plus reinforcement learn? I, I, well, I think it does. Um, y-yes, you could. I think for open source, I don't think I've seen... Yeah, I don't think s-- Yeah, I don't think I've seen open source models do that very well.

[1:00:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3614s) Um, it is still very hard. Um, yeah. Any other questions?

[1:00:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3621s) N-no? Okay.

[1:00:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3623s) You can answer this.

[1:00:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3625s) Someone did ask a question? Oh. Oh.

[1:00:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3627s) So what is the-

[1:00:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3628s) Yes. So sorry.

[1:00:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3630s) So the average, what is the average, average of all the actions? Um-

[1:00:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3636s) Oh, what is the B? What is the base model?

[1:00:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3638s) Yeah, I understand average, but like what is the average on reference model for what action, you know?

[1:00:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3643s) So it just like, your goal is to, uh, your goal is you see this current state of the model, like whatever the environment currently looks like, and you just wanna produce a number that approximates what is the total average reward.

[1:00:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3655s) Okay, I'll give you an example. Pretend you're playing chess or like Go or remember AlphaGo. You look at the board, the current state of the board, and just say, "What is the probability of the white player winning?

[1:01:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3666s) What is it?" You're not supposed to do any prediction. You just have to predict what is the probability of the white player winning by just looking at the board.

[1:01:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3674s) That's kind of the average reward.

[1:01:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3677s) So it's always low.

[1:01:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3679s) It's always low? Yes. Yes, correct. But remember, at the very, very, very end phases, like, you know, you might get higher reward, but that's the goal. You wanna, you essentially wanna predict what is the probability.

[1:01:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3688s) Always, you know, i-- for example, in chess- I'm sure there are, like, some steps you can take to make the reward higher. The question is, when the model sees this, you need to-- essentially, you need to say, "Is this board better than the previous boards?"

[1:01:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3702s) And so this model, you have to train as well. You have to train this model. It needs to output a probability of it winning. That's for the chess example.

[1:01:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3710s) Uh, does that kinda make sense or... No?

[1:01:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3715s) Yes?

[1:01:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3715s) But, so there's a policy model and reference model. Do we use reference model for this?

[1:02:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3720s) The value-- No, no, no. The value model's totally different. It's an-- There's three models.

[1:02:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3724s) Okay.

[1:02:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3724s) There is a value model which predicts the average reward of the state. The reference model is just the model that you started with, and then the policy or the actual model that you're changing is the out-- the final result of your model.

[1:02:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3736s) Like, the actual chat model. So there's actually three models.

[1:02:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3740s) So you would use policy model to get B as well?

[1:02:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3744s) This one, the B.

[1:02:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3746s) Okay. Got it.

[1:02:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3746s) You will see the current state. You will see the current state, and then you will see, okay, what is the actual... I think you do use the policy. No, you, no, you just look at the current state.

[1:02:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3754s) You look at the current state, and then you output a probability of whether this chessboard is good or bad.

[1:02:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3759s) I see.

[1:02:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3759s) Of some, like, zero point eight percent you're gonna win. Um, okay. Yeah, something like that. Y-yes?

[1:02:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3766s) So when we're estimating the advantage in PPO, uh, they tell you to take, like, the ratio of the new policy and the old policy to determine whether it's within-

[1:02:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3775s) Oh, yes, yes. Yeah, we'll talk about that. This is just a general, uh, simpler formula.

[1:02:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3779s) Okay.

[1:02:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3779s) Yes. We'll talk about that.

[1:03:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3780s) Okay, cool. I guess my question will be relevant then if you want to ask it then or no?

[1:03:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3785s) Oh, you can ask. Yeah, go.

[1:03:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3786s) Okay. Uh, I guess because the policy is predicting the next token-

[1:03:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3790s) Mm-hmm

[1:03:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3791s) ... we're-- that, that's the probability we're trying to reduce or increase based on the reward.

[1:03:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3795s) Yes.

[1:03:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3796s) Are you taking the ratio per token on the advantage while you're estimating the advantage, or are you taking the ratio across a turn?

[1:03:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3807s) That is a good question, and that is an active area of research because you could either normalize by all the tokens or the entire just one turn. Remains to be seen which one's better. [laughs]

[1:03:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3816s) Um, it's actually still people talking about that.

[1:03:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3818s) Because if you keep adding it, uh, uh, sorry, keep taking the,

[1:03:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3823s) the multiplication of all the tokens across your context window, you'll probably get a super low number, right?

[1:03:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3829s) Correct. Yes. So generally speaking, normally people just assume this, assume this rollout is correct, assume this chain of thought is correct, and they just do the very end. But then you do have to multiply probab-- Wait, I don't...

[1:04:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3841s) Yeah, you do have to multiply probabilities. So there is a multiplication somewhere. You will get very small, yes. Um, but you know, you'll get very small, but the numbers are relative, right?

[1:04:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3850s) So everything is very small, but then the smaller one-- the bigger ones are still very small, but it's still better. So they're all relative.

[1:04:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3858s) Yeah.

[1:04:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3858s) Any... Was there one more? Yes.

[1:04:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3861s) Yeah. It's relating to the REINFORCE, uh, slide.

[1:04:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3864s) Yes.

[1:04:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3864s) Um, so are you referring to the classical, uh, reinforcement learning algorithm, REINFORCE, or is it, like, some new thing?

[1:04:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3872s) Oh, no, no, it's very old. Yes.

[1:04:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3873s) Okay.

[1:04:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3874s) Very, very old. Y-yes.

[1:04:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3877s) Um, I wonder if you can, like, give some, like, advice on, like, how to think about this as a sort of framing or abstract level about, like, error propagation between, like, if you have a trained model which does the scoring or does the value function or whatever-

[1:04:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3892s) Mm-hmm

[1:04:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3892s) ... that itself is trained from data, it has some, like, error margin. Um, and that,

[1:04:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3898s) you know, you have some softmax function, for example, that, like, only one in a hundred times will produce the wrong thing, but, like, it has that probability.

[1:05:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3905s) Yes.

[1:05:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3905s) Like, how do we think about the, like, development over time of these models and, like, to what extent that error propagation is something that you can observe and measure-

[1:05:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3914s) Mm

[1:05:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3914s) ... or, like, you know, systematize and engineer around? Um, like, just, like, I don't really understand, like, what the state, the mindset is in this sort of-- in this process right now around that.

[1:05:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3924s) In my view, I think all of these formulas are just

[1:05:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3930s) made up. And so, like, the goal is to maximize reward.

[1:05:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3933s) Yeah.

[1:05:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3933s) But the question is, you need to, like... You can't just maximize reward because otherwise you might make the model really silly. Like, you might say, "Okay, what is two plus two?"

[1:05:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3941s) It just says four. Pretend your data set was just, what is two plus two, right? So, like, you literally just cheat. What is two plus two? What is two plus two?

[1:05:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3947s) What is two, two plus two? Just make the model just say four, four, four, four, four, four, four. Just four forever.

[1:05:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3951s) Yeah.

[1:05:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3951s) Do you want this as a model? Definitely not. So, like, we want-- It needs to learn, okay, if I give it the next question, "What is eight plus eight?"

[1:05:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3959s) It should not just say four.

[1:06:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3961s) Right.

[1:06:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3961s) Or what is two minus two? It shouldn't say four. And so the goal of all these algorithms is to somehow force the models not to, like, overfit to your question.

[1:06:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3970s) And so, like, these formulations are trying to do these things to, like, not overfit.

[1:06:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3975s) Yeah. Well, I'm thinking about, like, the chess example for-

[1:06:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3977s) Okay

[1:06:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3978s) ... you were saying. The thing which scores the board and produces this, like-

[1:06:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3981s) Number

[1:06:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3982s) ... a number-

[1:06:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3982s) Yeah

[1:06:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3982s) ... which is like, is this good or bad?

[1:06:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3984s) Yes.

[1:06:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3984s) Like, sometimes these well-trained models have these theoretical novelties that, you know, where they say, like, make this move, and it's like not-- the new state is not obviously good or whatever, but they somehow have, like, figured out to do this.

[1:06:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3995s) Yes.

[1:06:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=3995s) Um, and suppose that your training mechanism for the value function model, you know, hasn't picked up on something like that.

[1:06:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4003s) Mm-hmm.

[1:06:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4003s) In fact, there's, like, some error in the tendency of the value scoring model.

[1:06:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4008s) Okay.

[1:06:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4008s) Like, its probability of producing, like, a, you know, some sort of, like, perfect scoring of the board's position-

[1:06:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4014s) Yes

[1:06:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4014s) ... for, like, black versus white-

[1:06:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4016s) Yes

[1:06:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4016s) ... you know, is not always exactly right.

[1:06:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4018s) Yes, that's so-- Always not right. Yeah.

[1:06:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4019s) And, like, that will bubble up into your training process-

[1:07:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4021s) Yes

[1:07:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4021s) ... in some sense slowly.

[1:07:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4022s) Correct. Yes.

[1:07:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4023s) And I'm like, how do you think about that? Like, how do you-- Like, what is the, um-

[1:07:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4027s) The, the value model, you have to train it together. So it's like a combination of the entire algorithm. So the value model predicts what is the probability, but you actually have to train this as well.

[1:07:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4036s) And so that is actually the problem. Some people, you could train this, you could train this separately. You know, you can, like, get all the chess possibilities and then output what is the final number.

[1:07:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4046s) I think that's what some people do. You could train this in tandem with the model, actually. I think that's actually more harder. I don't know if that- You-- So there is always error in the value model, always.

[1:07:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4055s) But you have to train this model as well, so you will reduce the error. But there's always error. So I think there's like some numbers you can like force the value model to be like less, less prominent.

[1:07:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4063s) Like don't forcibly utilize the rewa-- uh, the value function. But in GRPO, we just get rid of the rewa- reward model, uh, the value model anyways. Um, so totally gone.

[1:07:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4073s) Um, no, no, so you don't need to worry about that anymore. Um-

[1:07:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4075s) Great.

[1:07:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4075s) Okay. I will keep going on. Let me just check time, actually.

[1:08:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4081s) Okay. Okay, so remember, the goal is the advantage-- We want to maximize advantage, not reward anymore. Advantage is the reward minus the average reward or the base, the base reward, right?

[1:08:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4096s) If the advantage is less than zero, it means that it is worse than average. If, if the advantage is more than zero, it means that it's better than average.

[1:08:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4105s) And so the goal is we want to do the action more if it's better than average on general.

[1:08:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4111s) Now to PPO, right? So like, I don't know if you guys have seen the PPO formula. It is ugly, but this is the PPO formula, right? So like it looks-- it's more confusing because there's like a clip, and then there's epsilon and blah, blah, blah, whatever.

[1:08:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4125s) But we could just sc- strip everything away. It's just, it's just the probability of the action given the state times advantage, right? We literally just discussed about this. Okay, minus a log.

[1:08:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4137s) Uh, okay, the log's gone. But anyways, it's just that. And then the rest is, the rest is trying to reduce overfitting.

[1:09:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4147s) And so remember-- So essentially this-- There is a thing called the division of the old model, and essentially it's the model that created the action. And the goal is we now want to maximize this likelihood ratio.

[1:09:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4159s) We don't just want to maximize the probability of the model. We don't want to maximize the probability of the action given the highest reward. We actually want to maximize the likelihood instead.

[1:09:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4168s) But what is this likelihood? So I did some numbers. I just made some numbers up. So this is the pack-- So pretend the, the top, the, um, numerator is zero point zero one, and the denominator is zero point zero one.

[1:09:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4182s) Zero point zero one divided by zero point zero one is one.

[1:09:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4186s) If the denum-- if the top is zero point zero one and the bottom is zero point nine nine, remember, these are all probabilities, you divide the top from the bottom, you'll get zero point zero one again.

[1:09:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4196s) If the top is zero point nine nine and the bottom is zero point zero one, you'll get ninety-nine, and so on, right? The last one's one. And so the goal is zero point zero one divided by zero point nine nine is zero point zero one.

[1:10:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4210s) This means that the action that you do is actually very likely, right? Because the bottom, the bottom thing is zero point nine nine, but we actually don't like this, right?

[1:10:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4218s) Remember, the top is zero point zero one. We do not like this. So the ratio is zero point zero one. And then the bottom is this, this action, the bottom-- the denominator is zero point zero one.

[1:10:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4229s) It is actually not likely, but we actually like this because the top number is zero point nine nine. And so when you multi-- when you do the division, you get ninety-nine.

[1:10:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4236s) So this is actually good. And so actually, we're not actually trying to maximize the probability. We're actually trying to maximize the likelihood now.

[1:10:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4245s) And so the question is, why don't we just maximize the probability, right? The first equation. Why do we need to do the division thing? Because if we maximize just the top, you will have reward hacking.

[1:10:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4256s) What is two plus two? It might say, "To solve this question, we need to do blah, blah, blah, blah, blah, blah, blah, blah, blah." And then suddenly it says, "Hello, hello, hello, hello, hello.

[1:11:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4263s) Hello, hello, hello," and then it says, "Four." Is this good? I don't think so, it's very good. We don't want it to say hello, hello, hello something, or like some weird trace in the reasoning model.

[1:11:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4273s) It does something weird. We don't want this to happen. And so actually, this, this, you know, hello, hello, hello, hello is actually very not likely. And so the goal of the division is to reduce these issues.

[1:11:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4288s) The epsilon part is called the trust region. Essentially, we don't want to make-- we don't want to do large steps for, um, PPO, right? We don't want to do large steps.

[1:11:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4297s) And the, the trick is we want to restrict them, right? So like you don't want to overfit the model, so now we restrict the model. And so epsilon could be like zero point two, zero point one, zero point three.

[1:11:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4307s) And the one minus epsilon is zero point eight. One plus epsilon is one point two. And the trick is we just want to not move the direction of the gradient that much, right?

[1:11:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4317s) We don't trust the model that much. We don't trust the algorithm that much, so we want to constrain it.

[1:12:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4325s) And then also the PPO, there's also a KL term. Um, there's another term. Um, essentially, what this does is we want the model to be as close to the supervised fine-tune model as much as possible.

[1:12:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4335s) We want it to be-- We don't want it to go so far away from the base model, um, or the pre-tra-- or the supervised fine-tuning model. So essentially, if it deviates too much, we want to tax the, uh, uh-- we wanna tax it.

[1:12:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4348s) And so this beta is like zero point zero five, and the KL divergence is the dist-- Okay, it's not a distance. It's like the distance between the current model and the pre-trained model.

[1:12:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4358s) And essentially, we want to also shove this into the equation. Um, so you can see with PPO, there's many moving parts. It's-- Who cares about the equation? It's not that complicated.

[1:12:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4368s) The point is all of these extra add-ons are just to reduce overfitting and not to make the model like randomly go to some weird state, um, that like, you know, overfits to like s- your questions.

[1:12:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4378s) And so the trick of PPO is they just added all these terms in to make training more stable.

[1:13:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4384s) And so the final equation is like this, this again. Um, hopefully you will... To be honest, no one even cares about the formula. It's not that important. Um, but I just tried to like break it down into pieces.

[1:13:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4394s) And the go-- Remember, the goal is to maximize this equation, right? We wanna maximize it. And normally, I just like to think about this one, right? You just need to learn this one, right?

[1:13:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4405s) You want to maximize the probabi-- So it's just this equation. Um, remember we did the table? Just this is enough. You don't need to learn the rest of the formulas.

[1:13:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4414s) It's not very interesting. Um, yeah. Any questions? Yes.

[1:13:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4422s) Like, the reason why PPO was preferred over, like, REINFORCE or whatever is because of the stability of-

[1:13:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4428s) Yes, correct

[1:13:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4429s) ... previous one. Could you go more in depth, like, what causes this instability? Why this, uh, minimizes the instability?

[1:13:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4437s) So the biggest problem is pretend you are like... Pretend you just started RL. Like, you, you have the pre- you have, like, the base model. You have, like, a supervised fine-tuned model, and then you do RL.

[1:14:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4448s) The gradient updates at the very beginning are gonna be gigantic, right? You're like, "What is two plus two?" It says four. But if it says five, you want to, like, penalize it dramatically.

[1:14:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4457s) And so the problem is you don't actually wanna do large steps, and so the goal is you wanna constrain it. And so the constraint factor is, like, you know, if the, if the, if the num- if the gradient update is extremely large, you just want to, like, constrain all the numbers, if that makes sense.

[1:14:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4472s) Yeah.

[1:14:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4472s) The goal is just to constrain the update, not to make it too large.

[1:14:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4475s) And then, so that's the clipping. What about the ratio?

[1:14:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4478s) Oh, the, the ratio, it's the KL divergence. Oh, sorry, not the KL, the likelihood. To be honest, I think I need to do more research. I would ask Gemini exactly [laughs] what it is. [laughs]

[1:14:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4491s) That's my answer. I'm probably not the best person to answer every single question. Yes, any other questions? Yes.

[1:14:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4498s) So for the denominator, you know, so that, this, this probability coming from, like, the reference model, is that the process that corresponds to it, or how we can... That you see on the down there.

[1:15:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4510s) Yes.

[1:15:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4510s) Um, it's the old one.

[1:15:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4512s) Yes.

[1:15:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4513s) So is that, uh, for the correct answer of, uh-

[1:15:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4518s) It's the model that actually created the action. And so the top one is all of the numbers that are actually, like... How do I explain this? The bottom one is the model that created the action.

[1:15:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4528s) So for example, you- the model says you wanna go up, down, left or right.

[1:15:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4531s) No, is that a, is that a correct action or the, the action-

[1:15:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4535s) Oh, it just created the action. Like, it could be anything.

[1:15:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4538s) Okay.

[1:15:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4538s) It could be the... So it's the ma- it's the maximum. It's whatever action the model says currently.

[1:15:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4543s) I see.

[1:15:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4543s) It might be wrong, it might be good, it might be bad. It's just any action.

[1:15:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4546s) Okay.

[1:15:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4548s) Any other questions? Okay.

[1:15:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4555s) One question.

[1:15:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4556s) Uh, yes.

[1:15:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4558s) Uh, has this been tried in latent space instead of the probability, uh, uh, PPO or for different probability as, uh, people try to simulate thinking in the latent space?

[1:16:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4571s) Or REINFORCE, PPO and REINFORCE.

[1:16:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4576s) I don't think so. Can I answer that question? I don't know. That's why-- [laughs] I don't know. Maybe research papers show it. I, I'm not sure. Any other? Okay. I will...

[1:16:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4585s) Okay, so GRPO, the trick from PPO is we re- remember, remove the value model. We get rid of it entirely. We do not want to estimate the average reward.

[1:16:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4594s) It's totally removed. Um, and the reward model is now removed as well for a reward function.

[1:16:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4603s) So we get... Yeah, we remove it, right? Remember, the value model's removed. B is a reward, value model. We get rid of it entirely. But what do we replace?

[1:16:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4612s) So the trick of GRPO is we do rollout or inference sampling. We get the answer, what is two plus two. You literally make four inferences. You just literally call the model four times.

[1:17:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4622s) It could say the answer is zero, the answer is one, the answer is two, or the answer is four. You can do, do... You do, like, you just literally call the model four times.

[1:17:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4631s) And you take the reward, right, zero... What is two plus two? The correct answer is four. So you want the last number to be one, but the rest is all zero.

[1:17:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4643s) And the trick is you literally just take the statistics of your current rollout. You take the statistics of all of this. You literally take the reward minus the mean divided by the standard deviation.

[1:17:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4654s) You get the Z-score. And this is your ro- this is your base model. This is your value model, right? This is-- There's no more value model anymore. It's just a number.

[1:17:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4664s) And so I did this on the table as well, right? What is two plus two? If you think it's zero, uh, remember the prediction could be zero, one, two, or four, and your reward could be zero, zero, zero, or one.

[1:17:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4676s) And if you take the mean or the average of all the rewards, you get zero point three seven five. If you take the standard deviation, you take zero point four three three zero one, and then you do the reward minus the mean divided by the standard devia-deviation, you get some numbers.

[1:18:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4689s) Remember, the number four is correct. That is why, you know, reward minus the mean divided by the standard deviation is one point four four. It's the largest number. And so that is why we need to, like, max- we need to essentially maximize that good answer, and we want to reduce the bad answers.

[1:18:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4707s) But why is it called group relative in GRPO? Because it's not just one question, it's many questions. It could be what is two plus two? What is four plus four?

[1:18:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4715s) Okay, but my graphs are all the same. My plots are all the same. But anyways, imagine there's like four different tables. What is two plus two? What is four plus four?

[1:18:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4723s) How do I create this Python function? You know, whatever. And there'll be four tables. And so the goal, group relative just means you-- for each question, we take the statistics within each group.

[1:18:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4736s) For example, what is two plus two? You create four-- You literally call the model four times, and you get some, you know, answers. What is four plus four? You call it four times, right?

[1:19:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4745s) Create Python code, you call it four times.

[1:19:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4750s) Yes, there are other factors of GR-- So essentially we already explained what GRPO is, right? Everything you need to know about GRPO we already explained. In to- in the total mathematical formula, it looks kind of like this.

[1:19:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4759s) Um, there's some rearrangement. For example, the minus beta, the KL divergence, is just taken out of the reward function. That's the only other difference.

[1:19:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4770s) Um, hopefully, it makes more sense about the parts of the GRPO formula and stuff like that. It's actually not that complicated to understand. The majority is just trying to reduce overfitting, right?

[1:19:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4779s) That's the whole goal, right? Minus beta times the KL divergence is to reduce overfitting. One minus epsilon, one plus epsilon is to reduce overfitting. The division reduce overfitting.

[1:19:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4789s) Everything's reducing overfitting, right? So that's all of machine learning and AI. It's just to make the training more stable and to reduce overfitting.

[1:19:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4798s) I would highly suggest there is-- these are the two things that I really highly suggest. Um, Nathan Lambert's Policy Gradients, um, book. It's online, though. Very, very, very, very helpful.

[1:20:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4810s) Um, and, um, Yannic's video on GRPO and stuff, very, very, very helpful as well. Um, yeah. And then now I will go into a Colab demonstration of GRPO. Um, uh, before that, like, does anyone have any questions?

[1:20:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4823s) Let me just check time. Questions, yes.

[1:20:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4826s) So looking at the formula, the GRPO formula, it looks like everything there is about exploitation and not so much exploration. Yeah, you can say that the exploration is between the new model and the old model, but how about, uh, if the models can look in a totally different part of the search space?

[1:20:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4847s) Because maybe the answer is there or, or, or better answer is there.

[1:20:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4852s) Because it, it looks to me that all of, all, all, all, all of these is, make more salient whatever information is in the base model in the end.

[1:21:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4860s) Yes.

[1:21:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4860s) That can mean memorization, but you make more salient the right memorization. In this case, the question of the two plus two.

[1:21:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4870s) To answer your question another way, I think it's actually because GRPO itself is the problem. Remember, the goal of all these algorithms is to force the model not to detract too much from the original model, right?

[1:21:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4880s) With this, like, minus beta KL divergence, you know, one minus epsilon. All of this is trying to make the model not go towards too far away from the original model, and I think that's the problem because you're essentially forcing the model not to go too far.

[1:21:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4893s) And so maybe there might be some new algorithm, I don't know, something, some other formulation which, you know, you want to go very far away. You could do that.

[1:21:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4904s) Um, I, I don't know if there are any...

[1:21:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4907s) I don't know if there's any research papers about that. I, I don't know.

[1:21:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4909s) Okay.

[1:21:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4909s) But you could-- Yes, you could do that.

[1:21:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4911s) Thank you.

[1:21:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4912s) Yes. Any other questions? Yeah, yeah. Yes.

[1:21:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4915s) You probably heard that Yann LeCun is saying that, like, don't believe in LLMs, right?

[1:21:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4919s) Okay. Yep.

[1:22:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4920s) And that's why he's pushing towards the JEPA-

[1:22:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4922s) Yes. Yes. Yes

[1:22:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4923s) ... for the energy-based models.

[1:22:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4924s) Yes.

[1:22:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4924s) So what do you think about that?

[1:22:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4927s) What do I think about it? I can't really comment, but I mean, he definitely is-- You should listen to what he says. Um... [laughs]

[1:22:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4933s) But you don't see anything like movements in open source, uh, in that direction?

[1:22:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4936s) I don't think so. I think open source, we kind of got captivated by RL, GRPO. I don't think so open source people are doing whatever he's talking about, unfortunately.

[1:22:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4947s) Of JEPA?

[1:22:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4947s) I think he needs to talk about them more. Yeah, JEPA. Yeah.

[1:22:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4950s) Yeah. Yeah.

[1:22:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4950s) And energy-based models. I-- unfortunately, I don't think so open source... Yeah.

[1:22:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4953s) Okay.

[1:22:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4953s) Maybe we should talk about them more, but yeah, I, I don't think so. Um, yeah. Yeah. Yes.

[1:22:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4958s) Yeah. So for group relative, uh, so GRPO,

[1:22:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4963s) I was-- So it's, it removed the value function of like-

[1:22:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4966s) Yes

[1:22:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4967s) ... the GRPO.

[1:22:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4967s) Yes. You got rid of it.

[1:22:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4968s) And then the... So for the rewards, the sampling of these rewards, I always thought it was very interesting, like, because you, you, with the LLM, you can actually create different types of samples.

[1:23:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4981s) Yes, correct.

[1:23:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4981s) My question is like, are there strategies related to understanding whether you want to have a larger variance or you want to have a larger group? And-

[1:23:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4990s) Yes

[1:23:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4990s) ... making sure that this mean convert, uh, is more related to like the, the value function, the true value function of like that LLM, let's say, let's just say at that state.

[1:23:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5000s) Because I'm not sure, like... Because it seems like when you, you constrain the group to be very, very small, you're going to almost, uh, certainly go through some kind of bias in the unobserved variables unless you have like maybe a large enough sample that it might--

[1:23:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5015s) So one of these larger traces would be way, way more valuable than, let's say, traces you would never get if you had a very small batch size.

[1:23:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5021s) So this is more about an optimization question. So in theory, you should make the-- You should make-- For example, I just selected four, right? What is two plus two?

[1:23:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5030s) Create four examples. You should do, you know, as many as you like. You know, three thousand, whatever number you like. You should do as much as possible. But remember,

[1:24:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5041s) AI is about optimization. This is gonna take forever. You know, it's all about efficiency. So probably don't do as many as you like. Um, but you should. In the limit, you should do that.

[1:24:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5050s) But you know, everyone can't just wait there waiting for the computer to spin. Um, so yes, you, you should do as much as you like. Um,

[1:24:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5057s) that's it. But yes, also for like recommendations, when you do inference sampling, you should set, set temperature as like, you know, one point two, one point five, set min P to be zero point one.

[1:24:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5068s) You know, something like that. If you set temperature to be zero, you will have the same answer every single time. So definitely don't do that. But you should have high temperature numbers to make the model, you know, produce new output as much as possible.

[1:24:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5080s) Maximize variability?

[1:24:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5082s) Yes.

[1:24:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5083s) Uh, or distribution.

[1:24:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5084s) You should try your best to maximize variability. Your outputs should not be all the same. Um, if it's all the same, I don't think the model is going to learn.

[1:24:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5091s) So you should make it as different as possible. So that's why you should set temperature to be one point two, one point five, whatever, some large number. Don't do too large though.

[1:24:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5099s) Um, any other questions? Yeah. Yes.

[1:25:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5103s) Yeah. I'm, I'm curious of like the situation where like all the rewards are, are null or zero, basically.

[1:25:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5111s) Mm-hmm.

[1:25:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5111s) And the model doesn't have any way of learning anything.

[1:25:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5113s) Yes, correct.

[1:25:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5114s) So you're starting, like you mentioned, like yeah, you could kind of pivot them all away from their behavior maybe. Yeah. You were probably gonna talk about KL later. Um, but like, yeah, if the model doesn't have the capabilities of actually-

[1:25:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5128s) Yes

[1:25:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5129s) ... answering the question-

[1:25:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5129s) Yes. Yes

[1:25:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5130s) ... like all the first steps are only-- all the, all the rewards are basically giving no signal at all of the underlying thing you're trying, trying to train. Like how do you deal with that?

[1:25:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5141s) I, I have faced that a lot of times with GRPO. Like moving to a larger base model helps sometimes

[1:25:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5153s) Yes, that's a good question. So essentially, you're saying the model, if the model starts off with, like, no reward, like every single update is like zero, zero, zero, zero, zero, zero, zero, zero, zero, it's not gonna do anything.

[1:26:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5165s) Yes, that happens all the time. But by chance, just by chance, you know, you have like some small, little, little, little probability, just by chance you will have some reward.

[1:26:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5175s) So that's the trick. You will see this

[1:26:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5178s) after 10,000 inferences, what is two plus two? Suddenly, the model says four. Suddenly, okay, just suddenly, just by random probability. Let's make this more. That's all. That's all of GRPO.

[1:26:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5189s) Yeah, like this is addition, like it's a super simple task. If it was like a proof of mathematical concept, it may never come up with the right solution.

[1:26:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5197s) Yes, may never, but remember, you're not doing this one question. You're also shoving this together with other questions. What is two plus two? What is four plus four? What is m- the, you know, derive the derivative of blah.

[1:26:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5208s) Do this Python function. This step is very large. You essentially shove this all together, and the trick is, in general, it works, in general. Maybe by bad luck it might not work.

[1:27:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5221s) But I feel like the bad luck won't last forever because remember, you're changing the samples, right? So like the question, what is two plus two, you're changing that. The next phase will be some other question.

[1:27:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5229s) And so the trick is just by chance you will have a good reward, just by chance, and we just force that to be more.

[1:27:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5238s) Does that kinda make sense? So it's all-- To be honest, it's all luck. Yes. It's all luck. We're just guessing or we, you know, we're, we're praying that there's gonna be some positive reward somewhere in the model.

[1:27:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5249s) There will be negative reward, right? So like if your model is really, really bad, you, you can do negative reward. And so you just don't wanna do the negative one.

[1:27:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5257s) You just wanna do the negative one less.

[1:27:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5259s) And by miraculous probability, you know, just rely on probabilities, you will get a good reward somewhere, just by chance.

[1:27:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5268s) Does, does that kinda make sense? I mean, all of the large model labs are just literally relying on the fact that that's what they're doing. They're just guessing. We're just praying for the GPUs to work, and then suddenly the reward comes out.

[1:28:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5280s) I'm being serious. That's exactly what they do. They're just waiting for the algorithm to work, and then suddenly, oh, okay. That's why people do random seeds as well. So for example, the initialization of the model might not be good, so you just kill the training run.

[1:28:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5293s) You do like five hundred training runs. Oh no, four hundred and ninety-nine of them are like zero reward. Oh, just kill them all.

[1:28:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5299s) No, like-

[1:28:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5300s) Don't release them

[1:28:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5301s) ... to extend to that topic, like maybe it's, it's worth it. Like if... I have seen online trainings are like GRPO, most of them stays flat forever.

[1:28:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5309s) Yes, very common.

[1:28:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5310s) And, and spending some more time on doing a small SFT step, so the model may get like five percent of those rewards correct-

[1:28:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5316s) Yes, that's the co- yes, I was gonna show you guys that

[1:28:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5319s) ... before it take off.

[1:28:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5321s) Exactly. So like you could force the model to answer some question. Like for example, you ask the question, what is two plus two? It's very easy, it's four. You just force it to learn, oh, okay, it should be four first, and then you do other steps.

[1:28:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5334s) That is actually why... Remem- Okay, I have to go back to all the slides. I don't remember... Okay, where is it? How do I... Okay, I'll exit. Uh, it's the same as this problem.

[1:29:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5345s) Where is it? This one. Right, someone asked about why don't you just start from the blu- you know, the pre-trained model to go to the green one. It's the same thing.

[1:29:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5353s) Essentially, the trick is we want to do some supervised fine-tuning to make it know some instructions, so it knows something, and then you wanna go to the reinforcement learning phase.

[1:29:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5363s) But if you wanna start from nothing, like just the pre-training phase, that's the hard part, right? Your reward might be zero, zero, zero, zero, zero, zero, zero, like zero forever, and then suddenly one, you know, suddenly.

[1:29:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5372s) No, but I start from ping most of the time. Like I always-

[1:29:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5375s) Oh, if you start from ping, ge-

[1:29:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5376s) ...

[1:29:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5376s) Okay.

[1:29:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5377s) Different models.

[1:29:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5377s) That's just unlucky then. [laughs] I, I think like if you, if you see z- zero rewards, most likely either, one, your reward function's not that good. Two, yes, doing priming or like, you know, make the model learn a little bit about your data is actually does wo- does help.

[1:29:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5390s) Um, so there are tricks to make it work. But generally, I would just say it's bad luck, just bad luck. Um, and unfortunately, you can't do anything. It's not your fault. [laughs]

[1:29:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5399s) It's, yeah, just unfortunate. Uh, yeah, yes.

[1:30:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5403s) How should we think about like when is... Or like what to expect from GRPO? Like are we... Is, is it gonna be just that this is the way open source catches up with closed source models?

[1:30:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5413s) Or is it something... Is another tool for like your average or like your, your competent ML engineer to be able to like specialize a model for a task? Like I, I just don't...

[1:30:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5422s) Yeah, is, is there consensus on like where, what this is gonna bring us to? Is smart people like you gonna give us a really good open source model, or is it that, you know, we should think about this as a new tool for specialization?

[1:30:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5434s) The algorithm is not special. The hard part is actually the reward functions itself and the data that you're gonna shove into the model. That's the hard part. So like I, I think there is a misconception like, you know, the algorithm is important.

[1:30:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5447s) No, it's not. It's useless. Who cares about the algorithm? You can literally just use, you know, the general, the function which I gave. You can just use any algorithm that you like.

[1:30:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5454s) But the problem is actually the reward function itself. I gave you some examples, you know, like what is two plus two? The answer is four. Yes, you can do distance based, but that's just one example.

[1:31:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5465s) Can you... Like, can someone make a function-- Can someone make a reward function for like trading? Stocks. That's-- You do that, do that, right? And then there you have like a model for trading.

[1:31:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5474s) Go ahead.

[1:31:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5474s) So you, so you think it's going to be more that because people are able to create reward functions like a little bit more easy, like similar to like you could create a prompt.

[1:31:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5481s) It's, it's an easier thing for most people to, to like iterate on, um, than-

[1:31:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5486s) It's actually quite hard

[1:31:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5487s) ... coming up, coming up... It's, but it's easier than coming up with the algorithm itself or whatever.

[1:31:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5491s) Actually, I think col- collecting... So in the olden days, large model labs will ask like, you know, large data providers like Scale or whatever to create data. Like, what is two plus two?

[1:31:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5502s) You literally have someone sit there and write, "Okay, the answer is four." But then you also have to do the chain of thought. Like, "Oh, I think the answer is four because of blah, blah, blah, blah, blah, blah, blah."

[1:31:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5510s) Or like, you know, "This is my working out." You literally have to ask someone sitting there to make the data.

[1:31:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5515s) Mm-hmm.

[1:31:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5516s) The trick is ge- no more. You don't need the data labeling step anymore. It's totally gone You have the answer and you have the question. The middle step is totally removed, but you still need to make the reward function.

[1:32:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5528s) You need to ver- you need to say, "Is the answer four good or bad?" For maths, it's very easy. For code, for code, it's somewhat easy. You know, you can check, oh, did you import the correct function?

[1:32:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5540s) Did you import the library? Did, did your code execute, you know, some other reward functions?

[1:32:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5545s) Mm-hmm.

[1:32:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5546s) But it's still hard to verify if your actual function's correct. For example, let's say your question wa- let's say the task was create the Flappy Bird game. How do you actually know that the output's good?

[1:32:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5556s) How do you actually know? We don't. You, you could, again, ask a human to verify, or you know, [smacks lips] let's test the Flappy Bird game.

[1:32:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5563s) Mm-hmm.

[1:32:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5564s) And then give it a good reward or bad reward. Or the trick is, did the game actually run? If it ran, plus one. Did you see the word Flappy Bird in the, you know, Flappy Bird inside of the functions?

[1:32:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5576s) If yes, plus one. Did you see the, you know, the image of the Flappy Bird sprite be used? If yes, plus one. Yeah, something like that. So like you don't-- It's still...

[1:33:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5587s) I would say the hardest part is writing the reward functions. And for open source specifically,

[1:33:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5593s) if, you know, the whole open source community starts writing reward functions, we can probably beat o3, o1, like, you know. Okay, plus compute, you still need compute. That's the problem.

[1:33:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5601s) You still need compute. But if you write good reward functions, you'll probably catch up in no time.

[1:33:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5606s) So the end state here is that you want an open version of the closed model. It's not... [stutters] I guess my original question is like, is this a thing that m- people are gonna use like prompts to have specialized models separately, or is this more that we want one or many good open models?

[1:33:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5625s) It de- Okay, that is a good question. It depends on which school of thought you're in. If you're in the thought that large language models already have the capability and you're just trying to accentuate it, then there'll be just one model, yes.

[1:33:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5637s) But this model can only learn some facts, because otherwise you're like over fitting and like it's not... But if you're in the second ha- camp, that the model actually learns something new...

[1:34:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5647s) Oh wait, did I say it right? I think it's the opposite way around. Um, the first one is you have many models. I so- sorry, I said it wrong.

[1:34:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5652s) The first one is you have many models, because the model doesn't actually learn that much. But if the second one is the model actually learns everything, then you have this one gigantic model.

[1:34:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5659s) I think OpenAI probably ascribes to that point. You know, like most large model labs think that actually RL can get you to AGI, right? It will know everything about everything.

[1:34:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5668s) Any single question you ask, it already knows. And so like, that's, I think that's where they're trying to go for. For open source, it's more harder. I think the open source community consensus for now, for now, is the model, it already knows your questions, and you're just trying to accentuate it.

[1:34:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5684s) And by doing reward functions, you're trying to weight the circuits more. You're trying to weight the model to know how to do these equations and stuff like that. So I think like

[1:34:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5693s) the goal of open source is, you know, if the entire community comes up with good reward functions, write them all, [smacks lips] then the problem is we need compute. That's the second problem, right?

[1:35:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5702s) If you shove both of them together, you will get O- O10 or something. I don't know. Um, right, imagine if every single person writes a reward function once per day.

[1:35:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5710s) Okay, that's probably too hard. Once per day, we have like, you know, seven billion reward functions, more than OpenAI can ever come up with, and you will defeat OpenAI.

[1:35:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5718s) But, you know, you need the compute part. That's the only problem. Um.

[1:35:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5723s) Thanks.

[1:35:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5723s) Okay. Any other questions? Yes.

[1:35:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5726s) Oh, sorry. Okay. I'm curious because when you said that like, um, yeah, we know GRPO is gonna get traces that may get correct, so those get rewarded.

[1:35:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5735s) Yes.

[1:35:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5736s) Um, how do you feel about, like, saving those traces-

[1:35:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5738s) Mm.

[1:35:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5739s) -and just doing SFT on those traces?

[1:35:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5740s) Very smart. That's what-- Yes, yes, yes. I don't know if large model labs do that. You could do that, yes.

[1:35:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5745s) 'Cause I feel like, yeah, we're just mining for those-

[1:35:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5748s) Good examples

[1:35:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5749s) ... traces that are correct.

[1:35:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5750s) The only problem I would say is pretend the question was what is two plus two, right? And then the model says... [smacks lips] Okay, the, pretend the model just says this, okay?

[1:35:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5759s) It says, "Oh, let me work out what is two plus two. I think it is, oh, you know, the number two means two apples, and I want to add two more apples.

[1:36:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5768s) I think the answer might be three. Hmm. But let me rethink about it. Wait a second, it's like four." Is that a g- Should you fine-tune on that? I mean, you, you could, but maybe it's like cheating.

[1:36:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5779s) Maybe it just says four by chance. Maybe like... Okay, I'll give you another example. Let's say that by chance... Okay, the question was what is two plus two? It says gibberish like, um, "I like to go to Paris for fun or whatever.

[1:36:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5792s) I don't know. I like to go to the, you know, this event," blah, blah, blah, blah, blah, blah, blah, blah, blah, blah, blah. And then suddenly it says four.

[1:36:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5799s) Yeah.

[1:36:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5800s) Just by chance. Remember, we're still rewarding this. We're literally rewarding this as good. But this is not good.

[1:36:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5806s) Yeah, but that's how we reward that slide back as-

[1:36:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5809s) No, so we, we reward it at the very end. Remember, we see the number four, it is good. The question was what is two plus two. The model can generate anything it likes.

[1:36:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5818s) It could-

[1:36:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5818s) And we can reward that path too, right?

[1:36:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5819s) Well, you, you could, but that gets harder. So the trick is people don't actually reward the steps in between. They just do the final step because otherwise it gets too complicated, right?

[1:37:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5827s) So like, what is the intermediate steps reward? It's way too complicated. So what you do is you just reward the final step. So if, if you see the number four, it's good.

[1:37:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5837s) But we don't know how we got there. So you should-- So yes, you could maybe at the very, very, very end step of RL, you can then use some data to do, do, um, fine-tuning.

[1:37:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5849s) Yes, you could. But I think like in general, it's because we don't know what the process is in between.

[1:37:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5853s) When you say we don't train on that thought or random-

[1:37:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5857s) Oh, no, we don't train on the thought. Yes, we don't. But rem-

[1:37:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5860s) Is that a problem if we train then?

[1:37:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5862s) We don't train on the intermediate step in between. You don't have to.

[1:37:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5866s) No, you don't have to. Yeah.

[1:37:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5867s) You, you could. You could. But remember, we don't know if the trace is a good or bad. We don't know. So you can't just take this trace and then do supervised fine-tuning.

[1:37:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5877s) Because pretend the answer was four is good, but we don't know the intermediate steps unless if you read the data, right? You could ask s- you know, some human labelist to like, "Oh, you know, please verify if this trace is good."

[1:38:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5888s) You could, you could. But then that kind of defeats the whole purpose of RL. So, like, you don't, you don't wanna do this. Um, does that kinda make sense or not really?

[1:38:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5897s) Yeah.

[1:38:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5897s) Okay. Uh, yes.

[1:38:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5898s) Can we see the demo?

[1:38:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5900s) The what, sorry?

[1:38:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5902s) The demo.

[1:38:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5902s) Oh, yeah, yeah, yeah. We... Yes, we will do that. Yes. Yes. Uh, yes, uh, que-

[1:38:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5905s) Um, if we have multiple categories of reward function, like one for math, one for Python-

[1:38:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5909s) Yes

[1:38:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5909s) ... what's the normalization among the rewards that are, like, best practices?

[1:38:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5914s) W- what do you mean by normalization amongst rewards?

[1:38:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5916s) So, like, if we have, you know, for four, you know, for the math one, two plus two, four gets a one, five gets 0.5, A gets zero. Then you have one for Python that might just be a does this compile, it's a binary, um, reward function.

[1:38:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5929s) Yes.

[1:38:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5930s) If we're running this in one big clump-

[1:38:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5932s) Yes. One batch. Yeah

[1:38:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5933s) ... like, what... How do we normalize the fact that-

[1:38:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5935s) Good question

[1:38:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5936s) ... we may have totally different types of rewards?

[1:38:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5937s) Correct. It could be like minus 10.

[1:38:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5939s) One row at plus 100 to negative infinity, the other person wrote a binary-

[1:39:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5943s) Very good question. That's your choice. Unfortunately, that's the problem of RL. It's all about human choice. Like, you, you will have to decide. You know, is the Python one more important than your, um, than your maths, what, what is two plus two?

[1:39:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5955s) Then you can weight it more. For example, your make two plus two the reward as minus one and one, and the Python function as, like, 1,000 and zero, right?

[1:39:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5964s) You, you have to decide on the weighting functions. That is, that is your choice. Um, unfortunately, it is a...

[1:39:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5972s) It's kind of like an art. You could, like, dumbly, you could just do everything as the same scale. I think that's what most large mo- I think that's what the large model labs probably do, is, like, everything, all the reward functions have the same scale.

[1:39:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5983s) You know, plus one, minus one, plus one, minus one. Not plus 10 and then minus 1,000.

[1:39:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5989s) So it's up to you.

[1:39:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5990s) Okay.

[1:39:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5991s) Yes.

[1:39:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5991s) And what about stuff like, you know, is this a good summary? Is this a poor summary? How, how are we, how are we creating the reward function?

[1:39:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5997s) That is the question. So, like, now you want to, like, analyze... Okay, that's where the LLM as a judge comes in. So, like, there is a school of thought that you can use a language model itself to, to make a number.

[1:40:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6008s) You can ask ChatGPT, "Is this a good summary or is this a bad summary? Please give me a score from minus 10 to 10." Ask ChatGPT. You, you could do that.

[1:40:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6017s) That's called the LLM as a judge thing. Um, there is a paper which shows that you can do this for some time, but then it breaks down. So you can't just keep calling the language model, you know, like...

[1:40:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6028s) It's kind of like cheating, if I would say. Like, you're trying to call ChatGPT to train ChatGPT. Like, it will work for some time, but then it will break down.

[1:40:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6037s) There was a paper, uh, I, I need to find the paper, but the paper showed that if you keep doing this, your actual reward actually goes backwards. Um, so, like, you will get more and more and more reward, and then suddenly it just, I don't know, by bad luck, again, it's always about bad luck, the reward just

[1:40:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6050s) goes back. Um, so... Yes, I'm being serious. Like, all of AI's about bad luck and good luck. Um, and, you know, optimization, trying to do efficiency, um, that's what everyone...

[1:41:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6060s) Yeah, un- unfortunately. Um, so, yes, you can use LLM as a judge. Um, is that kind of-

[1:41:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6066s) Okay. If I use LLM as a judge, doesn't it just end up being a teacher and student model or?

[1:41:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6071s) Yes. Y- but that's why, like, that's why sometimes... Essentially, the problem is, I, I need to find the paper. If you keep doing this, it will actually do bad.

[1:41:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6079s) I mean, intuitively, it kind of works, but then at some point... There is actually another way. You could ask a language model to generate reward functions. That is actually another school of thought.

[1:41:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6088s) You can actually ask a language model to generate 10, 7 billion reward functions. But the question is, are, is the reward functions good or bad? I don't know. Um, so, like, you now you need to, like, rely on the fact that the models are good or bad.

[1:41:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6098s) You could then ask another language model to verify the reward functions. So, yes, you could do this. Maybe that's what OpenAI's doing. I don't know. Maybe OpenAI's goal this whole time is, like, "Oh, let's generate all these reward functions, verify each of them, and then shove it into the function.

[1:41:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6111s) Let's see what happens." Maybe that's what they're doing. I, I don't know. Um, but yes, it is a student teacher. Um, uh, yes.

[1:41:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6117s) What's your opinion on how to make reward models at scale efficient for the open source world? Is it a bunch of distributed experts? Is it inverse learned? Is it, is it something else?

[1:42:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6128s) Do you mean, like, how to make reward functions more efficient in general?

[1:42:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6131s) No, I mean scalable in the sense of going over many different domains-

[1:42:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6136s) Mm

[1:42:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6136s) ... comprising, uh, past just coding and math.

[1:42:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6139s) Yes. The majority of reward functions currently, that's why it's called verifiable rewards, is, like, maths and coding. To be honest, I think coding's also hard. I th- I don't know why people lump...

[1:42:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6148s) So coding, you can't actually verify technically it's correct. You can just say it ran, or the output is most likely correct, right, for some functions. But for example, the Flappy Bird game, tell it to create a Flappy Bird game.

[1:42:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6160s) How do you actually verify if it even is the Flappy Bird game? I don't know. But you could, right? That's the whole point of the LLM as a judge.

[1:42:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6167s) You could take the output of the Flappy Bird game, ask the language model, "Does this look like the Flappy Bird game?" And if it's yes, okay, plus one. If no, minus one.

[1:42:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6176s) You could do that. Um, but you can only go so far. If... Does that kind of-

[1:43:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6181s) I'm just wondering what, what your opinion is to scale beyond that.

[1:43:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6184s) Oh. Hard to say. I think most... I, I think large model labs, they're currently just trying to use their own model to, to r- to, like, literally reward, reward it.

[1:43:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6197s) Like, a- as I, like, described. You know, ask it, "Oh, does this look like the Flappy Bird game?" If yes, plus one. If no, minus one. And I think maybe that's what...

[1:43:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6205s) I think large model labs, their view is if you keep doing this, you'll get to AGI. That's their view. I mean, if you think about it, it... You could, maybe.

[1:43:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6213s) But then I always go fall back to, oh, but you might be bad luck, it's not gonna work. Um, so, like, I, I think in general, I think bad luck will just, it won't work.

[1:43:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6220s) Um, you will only get so far, and then suddenly it just doesn't work.

[1:43:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6224s) Does that... Okay. Any other? Y- yes.

[1:43:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6227s) Um, how do you think about the scope of the task that you're, um, instilling to the model? For example, you can, you can train for the math, you can train for coding, you can train for planning.

[1:43:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6238s) Do you think if you keep it very, um, task diverse, does it work well or, or should we specify the specific task?

[1:44:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6245s) That is your choice again. So, like, if you want to specify, for example, you just want to make a legal bot, you're given some sort of court case, and if it's like, you know-

[1:44:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6254s) ... the plaintiff wins or the defendant wins, I don't know. You could just do law. Yes, you could. You could do that. But in my view, you should combine it with other sources.

[1:44:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6262s) You should combine it with some maths. You should combine it with some programming because the point is you don't want the model just to know, like you just, you don't want the model just to like overfit just to just law.

[1:44:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6272s) Maybe maths might be helpful just by, you know, by chance again, maybe. You know, maybe coding might be helpful. Uh, probably not, but like, you know, in general. Um, so like you should combine other source, um, other domains together.

[1:44:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6285s) Um, I feel like, you know, all the large model labs, their goal was to do every single domain possible, right? Like mine every single reward function in the whole world, make all the reward functions, shove it into the model, and just learns.

[1:44:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6296s) Um, so like, yes, you should do more domains if... Yeah.

[1:45:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6302s) There's another... Yeah.

[1:45:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6303s) Yeah. I have a follow-up question to the practical point of view. So, so what, what is the latest research in should we fine-tune... Say, say let's say for incredibly one, a smaller model.

[1:45:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6317s) So should we fine-tune the smaller model first or, or go with feature distilling to smaller model? Is that better for this particular thing, you know, uh, using GRPO and Q-learning?

[1:45:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6330s) So the notebook I will share will showcase you should probably do some supervised fine-tuning first. It's called the priming stage. Um, otherwise, you'll... Remem-remember the plot over here, the, the, the, this one, right?

[1:45:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6342s) You don't wanna be in the situation where like you're starting from like some bad, you know, pre-trained state and you're trying to go to the RL stage. Very not efficient.

[1:45:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6350s) But remember, AI is all about efficiency. You don't wanna do this step. So we do have to do some priming, you know, the SFT stage and the other stages, if that's your question or...

[1:45:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6359s) So should I, should we use bigger, bigger model first?

[1:46:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6363s) Oh, if you want to, yes. The bigger the model, the better. Yes.

[1:46:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6366s) I mean, it's, it's extra cost, you know. So this would... If you, if you can just do, if you just train the smaller model, do you think it's still efficient?

[1:46:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6375s) What's your-

[1:46:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6376s) That's the trick. So essentially, the research papers show that small models actually do work, confusingly enough, because essentially these small models, it just does longer thinking. It does longer reasoning traces if the model's smaller.

[1:46:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6390s) And if it's a larger model, maybe the m-reasoning trace is like smaller in general. So like I, I feel like the small models actually do work. They do break down though.

[1:46:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6398s) If you wanna do like very complicated reasoning traces, then maybe the small models might not work because, you know, there is only seven billion parameters. There's no-not that much space you can move.

[1:46:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6406s) Um, and so the large models, you just have more space to move around. And so that's why large models are better. If... I don't know if that maybe kind of...

[1:46:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6414s) I don't know if that answered your question, but-

[1:46:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6415s) No, yeah, yeah. That makes sense. So another question I have is one task that... It's like just why we, if we want to fine-tune for our use case-

[1:47:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6424s) Mm-hmm

[1:47:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6425s) ... like we need one task. Can we use the-- We can also use one, the distilled DeepSeek model, you know, which is already fine-tuned in other tasks. So we can, instead of working with base model, we can take that and then fine-tune.

[1:47:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6439s) Yes, correct. Exactly. Yes, that's what you should do. Yes. You can take a distilled model, like a already reasoning model, and then further fine-tune it. Yes, you could. Um, I would say it's a bit more complicated because you could do that, but remember, the reasoning model itself is already a reasoning model, and you're trying to fine-tune it

[1:47:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6456s) to become other re- Like you're trying to do some other domain. It might be easier, it might be harder. It's all about luck again. I don't know. So you have to try.

[1:47:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6466s) It's all trial and error. Um, yeah. Yeah, yes.

[1:47:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6470s) Two questions for you. One, like, um, in sort it's pretty empirical.

[1:47:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6474s) Mm-hmm.

[1:47:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6475s) So you can just like try and see what works and what doesn't and see what sticks.

[1:47:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6477s) Yes, correct.

[1:47:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6478s) Okay. And then the other side, uh, how are you keeping up with all the papers and all the content that's being put out? Like I'm sure it's a lot.

[1:48:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6485s) How are you learning, like some... The principles that you're like using to follow like latest work?

[1:48:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6491s) To be honest, I don't-- You don't need to follow. That's my view. Don't try to follow the latest research because sometimes there may, like in the next day, it's like rebuttal of the previous paper, and then the next paper says, "Oh, it's a rebuttal of the rebuttal."

[1:48:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6500s) I don't know. So I would not try to keep too much up to date with the latest research. I think the field has kind of matured, and it is mostly stable now.

[1:48:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6510s) You might have like some algorithm increasing accuracy by one percent or two percent or some efficiency. Remember, all of the papers are about efficiency. It's always about efficiency, making the training more stable, reducing overfitting.

[1:48:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6521s) It's always these similar, similar papers. Um, so I would say don't... You can keep up to date with papers. Twitter is very good as a resource. Sometimes I tweet about papers, although I, I don't suggest...

[1:48:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6534s) The Nathan Lambert paper-- The Nathan Lambert, um, book is very good. He keeps updating it. Where is it? Where did I put it? Um, this one. The RLHF book.

[1:49:04](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6544s) That is very good, so definitely read that. Um, he updates it all the time. And so maybe follow Nathan Lambert. He's actually a very good tweeter on like the latest research.

[1:49:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6553s) Um, so he's very useful. In general, there's a lot of noise in the RL space as well. You don't know if the research is good or bad. Like, you know, rebuttals on top of rebuttals.

[1:49:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6563s) So I would suggest people just to like try... It's just trial and error, right? Try to see if a reward function is good or bad. You know, is the loss not...

[1:49:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6572s) You know, is the reward just zero, zero, zero, zero, zero? Like unfortunately, something's wrong or you just... It's bad luck. Try again. Um, so it's just empirical. Yes. Um...

[1:49:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6582s) Are you gonna put these slides up anywhere?

[1:49:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6584s) Sorry?

[1:49:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6584s) Are you gonna put these slides up?

[1:49:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6585s) Oh, yeah, yeah, yeah. Yeah, yeah. Um, yes, these slides should be up. I was supposed to make a Bitly link. Um, I'll probably do that later, but I will share the slides.

[1:49:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6592s) Yes.

[1:49:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6593s) Like can you just post them on Slack, the engineer Slack?

[1:49:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6595s) Oh, yeah. Okay, I'll do that then.

[1:49:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6596s) Appreciate it.

[1:49:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6596s) Okay. Okay. Any... Uh, yes.

[1:49:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6599s) Yeah, I have, I have two questions. So, um, the idea that the capabilities already exist and-

[1:50:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6605s) Yes

[1:50:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6606s) ... during, uh, reinforcement learning, you're not adding new capabilities. When you're talking about the value model and the reward model, is that something that you are creating in the-

[1:50:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6617s) In the old PPO sense, you are-- the value model is a new model. The reward model is a new model. Yes. Remember, in GRPO, we delete the value model.

[1:50:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6626s) The value model's totally gone. We, we create the value from just statistics from the distribution. We essentially just create, you know, four... What is two plus two? Just create four examples, four trials, and then find the mean, find the standard deviation, and the data is your va-- data is your value model.

[1:50:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6641s) It's not even a model anymore. And then the reward model is no more as well. It, it's just reward functions. And that is why we call it reinforcement learning with verifiable rewards.

[1:50:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6651s) It's not normal RL anymore. It's like you replace a reward model as well if... Does that kind of make sense?

[1:50:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6657s) That does make sense.

[1:50:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6658s) Okay.

[1:50:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6658s) And my follow-up question is-

[1:50:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6659s) Yeah

[1:50:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6659s) ... so is it sound intuition that then there are some circuits within the existing model that have w-this, uh, idea of a reward, and so you're kind of weighting those, uh, circuits to approximate the reward that we are getting during training?

[1:51:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6677s) Yes. So the-- [lips smack] Again, there's two schools of thought. The first one is like

[1:51:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6683s) the, the question, what is two plus two? Somewhere in the model, somewhere, I don't know where, right, this high dimension of one point four trillion parameter space somewhere, it knows to calculate it as four.

[1:51:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6694s) Right? There is some sort of circuit inside the model, and then the goal of RL is just, just to maximize this circuit somehow by via, well, by these formulas and stuff.

[1:51:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6702s) You're just trying to maximize it. But that's one school of thought. The other school of thought is, oh, you know, RL's actually learning something. You know, like, it's actually learning how to do two plus two is equal to four, and it's not actually in the model.

[1:51:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6714s) Thank you.

[1:51:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6715s) Okay. Any other-- Yeah. Yes.

[1:51:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6716s) When you say capabilities-

[1:51:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6719s) Mm-hmm

[1:51:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6719s) ... of, of a model that already has them inside-

[1:52:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6722s) Yes

[1:52:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6723s) ... you mean knowing actually the, the answer to a question or knowing how to reason to get to a question?

[1:52:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6731s) That is a good question. Maybe both. I, I think it depends. It probably knows how to do the re...

[1:52:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6738s) It might-- For example, a contrived example. You get all of the entire world's data, right? Like, you know, thirty trillion tokens, get all of the data, and you just make a question that is not part of the data, right?

[1:52:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6749s) You, you could do that, right? What is ten billion, you know, some random number times some random nu-- You can make a math equation which is not in the data.

[1:52:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6757s) But somehow the model has learnt to do multiplication, has learnt to do addition somewhere. And so maybe this circuit for addition, for multiplication, you know, for whatever, some, you know, many, many, many circuits of these, like, functions, we just wanna accentuate them all, and that is what kind of RL is trying to do.

[1:52:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6778s) If... And yes, there's a reasoning circuit. So like somehow the model also learns how to do reasoning, and so we also want to make that more important. And so, you know, two plus two is very important, addition is very important, multiplication is very important, and so on.

[1:53:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6789s) We're just trying to like make all of these circuits more prevalent. But that's only one half of the AI community, right? That's only one half thinks like that. The other half is like, "Oh, but the model's actually learning.

[1:53:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6799s) You know, we're actually training the model to learn, and the base model actually doesn't know how to do reasoning." If... Does that kind of-

[1:53:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6806s) Okay.

[1:53:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6807s) Okay. Yes. Okay. Hopefully. Okay. Any other questions? Yes.

[1:53:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6812s) So last question on that. So for, uh, RL framework, what frameworks do you suggest? Like, I, I see the notebook, we use, uh, a new base one, but there is also popular one, VERL, V-E-R-L.

[1:53:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6824s) Yes.

[1:53:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6825s) So which one-

[1:53:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6825s) There is VERL, there is TRL. Um-

[1:53:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6827s) Yeah

[1:53:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6827s) ... Unsloth, like we, we also make a... It's not called a framework. It's more like we showcase that you can do, uh, GRPO and reinforcement learning with very low resources.

[1:53:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6837s) So we are the only package which allows you to do GRPO on like a free colab. And so, like, that's the only difference between us and everyone else. So for VERL, VERL was very good for large training runs.

[1:54:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6848s) But for now, Unsloth, like if you want to do like small experimentation, you want to try stuff out, you don't know what reinforcement learning is, you don't know how to make reward functions, you don't even know what reward function to do, you should utilize our notebooks.

[1:54:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6860s) And that's what I was gonna demo. Um, yeah. Yes.

[1:54:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6865s) So one question is, uh, RL, like let's say you don't want to use a thinking model or do chain of thought. You just have a regular task, right?

[1:54:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6872s) Mm-hmm.

[1:54:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6873s) Like which say calls some tool, et cetera. So, uh, what are your, like, uh, if you've done any experiments on that, what is the, if, uh, effectiveness of that?

[1:54:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6881s) Like using RL to just improve, like, let's say, tool use for your use case.

[1:54:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6886s) Yes. Yes, you can do that. Exactly. It should increase accuracy by quite a bit. If your accuracy, if your accuracy before with tool use was not very good, RL should definitely help.

[1:54:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6894s) And if you're like R-- The trick of RL is it reduces overfitting. I think that's the trick because you do, you do multiple inferences. You don't know which one's correct, but you're trying to like maximize some good ones, right?

[1:55:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6905s) Some good ones. The problem with general fine-tuning is you're kind of like overfitting the model. And so the trick of u-- the trick of reinforcement fine-tuning is you can essentially reduce overfitting.

[1:55:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6916s) So the model actually learns how to do tool calling, not just, "Oh, you know, I see someone's trying to do a restaurant order. I just want to call DoorDash to do order," or something, right?

[1:55:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6926s) But it actually learns, "Oh, okay, because the person wants to order food, I should or-order DoorDash." It's like reverse thinking. Um-

[1:55:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6933s) Yeah.

[1:55:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6933s) So it should definitely help.

[1:55:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6934s) Yeah. Because in some of my experiments, like unless, like I try not explicitly asking the model, like a regular instruct model, right? Go and open it to, like, just do some task, right?

[1:55:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6945s) And it does not, or unless it, uh, it does not automatically start the thinking process unless you explicitly prompt it that, "Okay, first, uh, think and then answer."

[1:55:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6954s) Yes.

[1:55:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6954s) I was, I was trying to check if like j-just without explicitly asking it to, uh, start the thinking process, just to improve the tool use accuracy itself, does it start thinking?

[1:56:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6965s) And that, I think if that did not happen because it, uh, yeah.

[1:56:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6969s) You don't need to do... So GRPO, generally people utilize GRPO and like reinforcement learning algorithms to create the thinking process.

[1:56:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6975s) Mm-hmm.

[1:56:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6976s) That's because it's like a artifact of GRPO. Just by chance, they see the reasoning process. You don't need it. So maybe by chance, by luck-

[1:56:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6984s) Somehow it learns how to do tool, tool calling, and it's not some thinking process. It could be some weird symbols maybe. You know, I don't know. It could be like using some other ...

[1:56:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6993s) You know like sometimes models have like different languages suddenly? It could be like that. You know, randomly it learns how to do tool calling. It made some new programming language internally, I don't know, but it could have done that.

[1:56:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7003s) In this case there was no thinking process.

[1:56:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7006s) Yes.

[1:56:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7006s) It just directly gave the output because, like, let's say you sample like 10 trajectories, and none of them have a thinking process. Then it's never, it never explores those paths at all.

[1:56:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7014s) For now it will never. But remember, it's all about luck. Over time you will have a thinking process. Just by miraculous chance there was a thinking process somewhere, and then, "Oh, you should do this more," and it would just do this more.

[1:57:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7026s) But to make that more probable, like we should prompt it, uh-

[1:57:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7029s) You can prompt it. So essentially in the system prompt, you can say, "Please put your working out between this box." You could force the model to create the working out.

[1:57:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7039s) You could do that. Y- you could. Um, but is this the most efficient? I don't know. Y- you could. You could say, "Oh, please create a new language that I don't understand which does tool calling," and then it does some weird symbols and then, oh, it do- does tool calling.

[1:57:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7056s) I don't know. But yes, you, you should prompt it. It should make it more effective.

[1:57:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7060s) Mm-hmm.

[1:57:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7061s) Okay. Any other ... Yes. What's the secret sauce of Unsloth to make the training fast and, uh, efficient? Oh, we, we utilize Triton kernels. We do like kernel optimizations.

[1:57:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7072s) We reduce memory usage by 70%. Um, there are lots of optimizations that we do to make training faster, and more memory efficient. Can you talk about it later? Yes.

[1:58:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7080s) Later. Yes. Yes. It's not the main focus, but yes, we will talk about that. For vLLM specifically, we use ... Okay, that's actually the notebook. Oh, before that, do we have any other questions?

[1:58:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7089s) I, I ... Yes.

[1:58:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7091s) Real quick, like, with all the focus on test time scaling these days, and also papers, uh, claiming that even the test time reinforcement learning can get efficiencies in performance-

[1:58:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7099s) Mm-hmm

[1:58:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7100s) ... do you see any kind of reinforcement learning that kind of improves the test time learning capabilities in terms of-

[1:58:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7107s) The ... Actually, the DeepSeek paper talks about this. There is pass@K and majority@K. I think they said that if you do test time, test time scaling, I think it improves majority.

[1:58:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7117s) I, I think that was correct. You need to read the ... I'll have to reve- revert back to the DeepSeek paper. But they did say ... Remember, test time scaling is different from reinforcement learning.

[1:58:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7125s) They are different methodologies. Test time scaling is calling the model 10,000 times, and then, you know, then you just check, you know, by average what ... Okay, you, you ...

[1:58:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7135s) For example, you ask ChatGPT, "What is 2+2?" It might say 4. You know, it says 4, 4, 4, 4, 4, and suddenly it says 5. I don't know, by chance it says 5.

[1:59:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7143s) It says 0. And you just take the most likely answer. That's called test time, test time scaling.

[1:59:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7148s) Right.

[1:59:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7148s) And then reinforcement learning's kind of different. It's more like, oh, we want to like make ... We want to actually train the model to actually do the whole trace, and you don't, you don't need to do ...

[1:59:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7157s) You don't need to output 10,000 examples and get the best answer. You just do one.

[1:59:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7162s) There's also test time optimization. We have few, for example, kind of optimizing your, uh ... Things like DSPy that, that does, like, you know, prompt optimizations things like that, right?

[1:59:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7171s) So there's optimizations you can build on a test time-

[1:59:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7173s) Yes. Correct

[1:59:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7174s) ... as well.

[1:59:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7174s) Yes.

[1:59:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7175s) Is there anything that is feeding into the reinforcement learning methodology itself that improves the test-time optimization?

[1:59:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7181s) Yeah, so the trick is you do the RL step, and then you do test time compute. You will actually make the accuracy much higher.

[1:59:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7187s) There's no pre-time there.

[1:59:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7189s) You ... That's a good question. You could. Kind of GRPO's kind of like that, right? So GRPO you do test time scaling in, in the actual reward function. You literally call the model, "What is 2+2?"

[2:00:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7200s) Do test time scaling, and then you aggregate the results. So it's like GRPO itself is doing test time scaling internally. You could

[2:00:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7209s) ... That sounds like a new research paper. You could do that, I guess. Yes.

[2:00:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7213s) Okay. I will have to go to the notebook now. Um, so in order to access the notebook, you can go to our GitHub page, um,

[2:00:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7223s) which ... Until my internet actually loads. Um, so if you go to Unsloth, right, the GitHub page Unsloth, there is a button called Qwen3 GRPO, right? And you can click Start for free.

[2:00:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7233s) That's how you get the notebook. Or you can go to our docs, um, which have the notebook. Um, so remember, go to the GitHub page and then click Start for free, um, yes, for Qwen3 GRPO.

[2:00:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7243s) And then you will get this notebook. Um, generally it's dark mode, but I know in presentations, you know, presentations, I don't think so people can see that, so I will change this to li- light mode.

[2:00:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7255s) Um, so we utilize vLLM behind the hood. So vLLM ... Does, does anyone not know vLLM? I think that's a good question. Who does not know vLLM?

[2:01:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7269s) Okay. 100% you must use vLLM, right? So, like, for all open source, how do you serve a large language model? Please use vLLM or SGLang, um, or, you know, uh, I think Hugging Face has one as well.

[2:01:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7281s) So, like, these are the best open source libraries to serve open source models. Um, you know, like you have a GPU, how do we actually serve Llama 3? You know, how do we serve Llama 4?

[2:01:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7290s) You use vLLM to serve it. The trick of Unsloth is ... So Unsloth is a package for fine-tuning, for GRPO, for reinforcement learning, for whatever you like, continue pre-training, whatever.

[2:01:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7300s) And the trick is we just optimize it. We make it much faster, you know, use two ti- use, um, 70% less memory, um, make it fit on a free Colab.

[2:01:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7308s) Um, remember, please use free Colab resources. You know, Kaggle has 30 hours for ... I already said this again. Ka- Kaggle has 30 hours of, for free per week of GPUs.

[2:01:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7318s) Please utilize them. Um, they won't be unhappy. You know, please utilize them. Um, and yeah, so you install Unsloth and vLLM. Um, and we have this thing called the FastLanguageModel class, which essentially you can call a model.

[2:02:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7333s) Um, for example, we, we will now utilize the Qwen3 base model, right? So, like, remember I told you not to do this, right? But we are ... Anyways, we're gonna do it.

[2:02:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7341s) Um, this plot, where is the plot? Um-

[2:02:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7346s) We are going to do the dark blue dot to,

[2:02:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7351s) to the, um, the dark green. Um, yeah, that's what we're gonna do. [laughs] We're actually not gonna do what I suggested not to do. Um, but anyways, um,

[2:02:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7361s) we're gonna do that. Um, you also have to se- set a max sequence length. So for example, if you wanna make it longer, you can set it for longer, right?

[2:02:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7367s) If you want longer reasoning traces, you can increase the maximum sequence length. We set it as two thousand and forty-eight. Um, if you set it for larger, the free GPU will run out.

[2:02:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7377s) Um, so that's the problem. You can also load in four bits. So if you wanna do four-bit quantization, you can make the model go to four bits. You can reduce memory usage by quite a bit, so you can do that as well.

[2:03:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7388s) Um, and remem- we are utilizing LoRA, which is a parameter efficient fine-tuning method. Um, you don't need to fine-tune every single weight inside the entire model. Um, this will be very, very, very costly.

[2:03:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7399s) Instead, we add small weights to the model to fine-tune it. Um, and so that's the trick that we do.

[2:03:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7405s) And because we utilize vLLM directly, we do a trick. We actually re- reduce memory usage by fifty percent. The trick is we share vLLM's weights directly. Um, other training frameworks, what they do is they have to copy vLLM's weights, um, because you have to...

[2:03:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7419s) You have the model for fine-tuning, and you have the vLLM weights. The trick that we do is we actually share the vLLM weights directly, so you can reduce memory usage by a further fifty percent.

[2:03:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7430s) We use something called the unsloth gradient checkpointing, which reduces memory. Okay, essentially everything in AI is about reducing memory usage, more efficiency. You know, everything that we do is just efficiency.

[2:03:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7439s) Um, so everything that we set is for efficiency purposes. Um, your LoRA rank for, if you do LoRA, please set it to be the alpha to be two times the LoRA rank.

[2:04:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7448s) Um, it, it speeds up training dramatically, so please do that.

[2:04:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7452s) Some, lots of stuff, right, compiling. We do, like, automatic compiling and stuff like that. You don't need to read the, all of this. Um, and here is the bulk.

[2:04:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7460s) This is the most important part. Someone was asking about, you know, about a prompt. You make a system prompt, right? You are given a problem. Think about the problem and provide your working out.

[2:04:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7471s) Place it between reasoning start and reasoning end, right? So, like, the reasoning start is start working out and end working out. So it should look something like this. Um, if you, you know, it does, uh, start working out and end working out.

[2:04:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7487s) Right. You are given a problem, think about the problem, provide your working out. Place it between start working out and end working out. Then provide your solution between solution start and solution end.

[2:04:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7496s) So it should look something like this. Um,

[2:05:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7500s) and this is the system prompt that we're going to use for reinforcement learning. Remember, you can customize this to however you like, [snaps fingers] right? You don't have to say you are given a problem.

[2:05:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7508s) You are given a legal case, right? Think about the case and provide, provide your, I don't know, legal thinking. I don't even know. I'm just making stuff up. I don't know.

[2:05:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7519s) Whatever. Provide... Place it between, I don't know. It can be literally anything. S- What, um, thinking. I don't know. I don't... You can even make spelling mistakes. It doesn't really matter, right?

[2:05:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7531s) End thinking. The whole goal of RL is you can design your reward, you can design the system prompt to whatever you like, right? I think that's the main problem, is like people think, "Oh, you must follow DeepSeek think," right?

[2:05:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7542s) Think, right? You need to... People see in DeepSeek think, right, and </think>, right?

[2:05:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7550s) You do not need to follow, uh, you do not need to follow this, right? You do not need to follow this at all. You can make it up entirely, right?

[2:05:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7558s) This is customizable to whatever you like. The hard part is because we are using a base model, remember this is a base model, you have to make a chat template as well.

[2:06:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7569s) Um, this is the more annoying part. You can just copy and paste this chat template. You do not need to do anything else. Um, just, you know, literally copy and paste it.

[2:06:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7578s) Um, the base model does not have a chat template, right? A base model, when you call it, you can't actually call it for conversation. You can't... It's not ChatGPT, right?

[2:06:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7587s) It's just a base model. It doesn't do anything. So you need to specify a template for it to understand how to do conversations. And so this is kind of like a template that we did.

[2:06:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7596s) It's a very, it's very generic. You can just copy and paste this. It should be the same for anything.

[2:06:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7604s) And then we show... So after you, uh, do the chat template, we show an example of how to actually utilize the chat template and the tokenizer, right? So for example, if you ask what is one plus one, you do the reasoning process.

[2:06:54](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7614s) It will say, "You are given a problem. Think about the problem and provide your working out," blah, blah, blah, blah, blah. And then the question, this is the question.

[2:07:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7621s) "Your question is what is two plus two? Remember, the answer is four." And so start working out. This is what you give to the model. You give all of this to the entire model,

[2:07:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7632s) right? All of this, um... Okay, I can't really highlight. All of this you will give to, into the model, and the goal of RL is you want to create the working out process automatically, right?

[2:07:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7640s) The RL algorithm will automatically create the, uh, you know, the working, the working out or the thinking process. And then finally, it will say four. Well, hopefully it will say four.

[2:07:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7649s) And the goal is if you see the wor- if you see four, you want to make the reward higher just for that.

[2:07:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7655s) Now, someone was talking about, um, you know, fine-tuning with the, um, you know, instruct fine-tuning first. Again, remember, we go back to this diagram. We wanted to start from the blue dot to go to the green dot, but we found it doesn't actually work. [laughs]

[2:07:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7670s) So don't actually do this. The trick is we go back to this diagram. We actually want to take the pre-trained model, do some fine-tuning, do some supervised fine-tuning, and then go to the green dot.

[2:08:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7683s) And so this part we show that you should actually do some supervised fine-tuning. You need to do some fine-tuning to prime the model, right? The goal is you want to learn, you make the, you want to make the model not just output zero reward forever.

[2:08:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7695s) And so this dataset allows you to prime the model to do supervised fine-tuning.

[2:08:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7702s) So for example, the problem is, you know, what is the sum of all the real numbers, blah, blah, blah, blah, blah. And then you use DeepSeek-R1, so this is a trick, this is a hack.

[2:08:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7711s) You use DeepSeek-R1 to create some examples, and you shove this during the fine-tuning step. And essentially the model already learns how to do some reasoning, and that's the trick.

[2:08:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7720s) This data set is very small. It's only seven thousand rows, right? You don't need to have that much data for just this first step. You can have, like... I think I only used six hundred rows.

[2:08:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7728s) Very, very, very less data. So this is just data preparation step, not that important. Um, I need to skip to the reward function. This is the most important part of the model.

[2:08:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7738s) So this is the supervised fine-tuning step. So all of this is the supervise- supervised fine-tuning step. So this, this part, this part of the model, um, that's this part.

[2:09:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7748s) So not that important. Um, okay, we skip all of that. This is the most important part. The reward function creation is the most important part, and I feel like, you know, the majority of people, like, neglect this part.

[2:09:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7760s) It is the most hardest part to do. Um,

[2:09:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7765s) okay, let's see. Where is the reward function? Oh, here it is. Okay.

[2:09:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7769s) For example... Okay. No, no. Th- this one is a regular expression to match if your format is correct. For example, remember we have-- we asked the question, we asked the model to say, "Please put your working out between start working out and end working out."

[2:09:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7785s) This regular expression essentially, um, essentially rewards the model to see start w- working out and end working out. If it doesn't have this, you will actually penalize it, and so this is one reward function that I created.

[2:09:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7799s) For example, I give it an example. If you say, "Let me think, end working out,"

[2:10:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7805s) it extracts two. Yes, that's good, but remember, we force the model to say, we force the model, "You must generate the answer between this and this." And it successfully extracted two, so that's good.

[2:10:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7817s) But, you know, also sometimes a model might generate some random spaces. It's possible. You know, the model might not actually-- the model might not follow your exact format. We still try to match it, right?

[2:10:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7826s) Even if it generates extra spaces, we still successfully match the number two, so that's good.

[2:10:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7833s) This is a reward function, right? So essentially what we see is if it matches the format exactly, we add the score by three.

[2:10:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7841s) If not, we just put zero. And remember, this match format essentially matches regular expression. We have to create it by hand for matching the format.

[2:10:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7850s) This number does not have to be plus three. It can be plus three hundred, whatever you like. It can be plus one. I don't know. It can be anything that you like.

[2:10:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7857s) But I just found plus three to work fine. Um, so you can do whatever you like, um, yeah, anything. And remember, the score is zero if you don't see it.

[2:11:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7865s) You can also do minus one. For example, if it's else, right, if it's not good, you can also just score minus, right? Minus three. You can minus three points from it, so up to you.

[2:11:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7874s) You can design your reward function as whatever you like.

[2:11:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7878s) But remember, if the model, if the model output is not exactly following your format, we should still at least reward it a little bit, right? Otherwise, the reward would just be zero, zero, zero, zero, zero.

[2:11:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7890s) So the trick is, if we see a keyword, we plus one, and if we don't... Oh, sorry. Plus zero point five if you see the keyword. And if you don't see the keyword, right, if you see the keyword this, if you see this in the output, you should at least plus zero point five.

[2:11:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7905s) But if you don't see it, then you minus one, and so this essentially allows you to partially reward the model.

[2:11:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7915s) More reward functions, now it gets more complicated. This alle- this large reward function essentially allows you to calculate the distance-based scoring. For example, remember we said, um, over here, um...

[2:12:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7926s) Where is it? Um, this one, right? What is two plus two? Four is, is correct, but three is also a better answer than D, right? If you ri- if you output D, it's definitely wrong, right?

[2:12:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7938s) If you output five, it's okay, but it's wrong. And so this function essentially allows you to take the good answer... So, sorry. This is the guess divided by your true answer, and it's like a ratio, and this ratio essentially allows you to reward...

[2:12:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7954s) If your number is close to the actual answer, you give it higher reward. And if your, if your answer is very, very, very far off, then you penalize it by minusing reward, and so this essentially allows you to do that.

[2:12:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7968s) If it's exactly correct, you also add five points.

[2:12:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7973s) And so this, this is probably the mo- this is probably the most important reward function. Um, but this is only for maths. Um, for other, like, code and stuff like that, you have to create more reward functions.

[2:13:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7985s) Now we test if our reward functions actually work. Um, and yes, it extracts the numbers. Um, this is just format reward, sorry. This is just extracting the solution, and you can see that it extracted zero point three four.

[2:13:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7996s) It extracted this number, it extracted this, and extracted this. Um, if your reward function is not working very well, you probably did something wrong in the re- regular expression, so please, like, edit that.

[2:13:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8008s) And then this is helper functions. Oh, this is another, another reward function. If you see, if you see the number one two three comma four five six, we want to remove the comma because you can't actually convert this into Python.

[2:13:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8021s) So you wanna remove the comma. Um, and then if it's equal to the true answer, you plus three point five reward, and if it's not, then you minus one point five reward.

[2:13:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8033s) More data set preparation functions. Not that important. Um, and here is the meat of the code for training, right? We call vLLM. Top P is one point zero. Um, you don't-- It's not that im- you can probably-- It's probably not a good...

[2:14:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8047s) One point zero just means you're sampling the entire space, um, so that's good. You can set this to, like, zero point eight or something else, up to you, but I generally set it to be one point zero to be, like, full sampling of the entire space.

[2:14:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8058s) Min P is zero point one. I suggest people to use this because otherwise the model might, like, go into, like... It might do inference of, like, random outputs, so p-- you know, use zero point one.

[2:14:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8069s) And temperature. I did suggest people to increase temperature to zero point-- one point two, right? Or you can do one. Um, try to increase your temperature as much as possible.

[2:14:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8078s) The more temperature you increase, the model becomes very, very, um, creative, right? It, like, creates random outputs. If you increase the temperature too much, like, you know, two Your model will be like gibberish.

[2:14:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8089s) So probably don't do too large numbers. So I normally suggest one point zero, one point one, or one point two, or somewhere around there. You should utilize min P together, right?

[2:15:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8100s) You should utilize min P together with high temperature numbers. Um, there is a paper about using temperature one point five and zero point one min P. You should utilize that.

[2:15:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8111s) There are some o- some other things that we utilize. Um,

[2:15:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8115s) num generations is very important. I set this to be four. This number is, is this thing. Um, where is it?

[2:15:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8126s) This number is this. How many, how many, like, uh, how many roll outs do you wanna do? How many inference steps do you wanna do for GRPO? Right. We chose four, and so four will just means what is two plus two, it will create four, four options, and so that is this number.

[2:15:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8142s) If you increase this number too much, you will use much more memory. Um, you should increase this as mu- as much as possible, if you can. Um,

[2:15:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8150s) and there's like gradient-- uh, there's like batch size. We set this to be one. Um, the trick is the batch size times the gradient accumulation is equivalent most of the time.

[2:16:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8160s) Um, GRPO is not. But essentially, what this does is if we do one, it just means we're doing one... What is one, what is two plus two? If you set batch size to be three, then we shove all of these three examples together into one.

[2:16:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8176s) Generally, you should set batch size to be much larger. Um, the problem is if you set batch size to be too big, you're going to use more memory. So the trick is instead you do gradient accumulation, you set this to be sixteen.

[2:16:26](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8186s) That's the trick. Um, gradient accumulation, it essentially allows you to do addition of gradients over time, and you can skip using too much memory.

[2:16:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8196s) And then there's like evaluation. If you wanna do evaluation, there's some functions for that. Um, and then we shall see the training. Um,

[2:16:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8204s) you will get a large table of numbers during the training process. This took two hours and fifty-four minutes on a free Colab. Um, look at the reward column, right?

[2:16:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8213s) The reward column. Minus seven point five, minus five point five, minus five point five. All very bad. Oh, and then suddenly, plus thirteen. Just by chance, suddenly, it's plus thirteen.

[2:17:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8223s) Remember, GRPO, the trick is if you see this plus thirteen, let's maximize this even more.

[2:17:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8229s) And then it's... Oh, but then it didn't really work, so it goes back to minus seven point five, minus five point five, minus seven point five, and so on.

[2:17:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8236s) And then plus eleven. You see another good reward. We want to maximize this as well. And so so on, so on, so on, right? That, that's the trick of GRPO.

[2:17:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8245s) By luck, by chance, literally by luck, you will have good answers. By good answers, you wanna maximize this. And if you keep looking down, right, if you s- keep scrolling down, in the end-- Okay, I need to make a plot.

[2:17:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8258s) But in general, your reward will increase over time, right? Look, these are all positive numbers now, right? These are all positive numbers. Your minus numbers are getting less and less and less and less.

[2:17:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8266s) Um, I think if I can-- I don't know if I can plot this, but okay, I pr- I'll plot this later. But essentially, if you plot this over time, the reward will actually increase over time.

[2:17:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8276s) There is also other numbers, like completion length. So essentially, remember, when you use a reasoning model, the reasoning trace can be extremely long. So this column just tracks how long the reasoning process is.

[2:18:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8286s) Um, it's... Over time, in general, the reasoning length should get longer and longer, um, but sometimes not always the case. Um, yeah, not always the case. There is also another column called KL divergence.

[2:18:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8298s) This essentially tells you how far the model is, the, you know, the final model from the original model. And the larger the number, it means it's getting very, very, very far away from the original model.

[2:18:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8308s) Um, in general, this number should get bigger over time, in general. Um, sometimes it doesn't move, but you should make this number go as much, much higher as possible.

[2:18:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8316s) Um, and then we also f- we made separate reward functions. Each of those reward functions also has their own reward. Um, the most important one is the last column, right?

[2:18:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8328s) Or the second last column. These are the two numbers. So in, in RL, there is a problem. Most RL fr-- uh, most RL training runs just follow the format, and it doesn't actually learn.

[2:19:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8340s) So the format th- columns are not important. Do not look at the format columns. These are useless. You need to look at the last two columns. And if you look at the last two columns, right, rewards check, check numbers, this essentially checks if the output is good or bad.

[2:19:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8353s) You see that it's minus two point five, minus two point five, not very good, and then suddenly, three point five, right? Three point five is good. We want to maximize this.

[2:19:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8361s) If you keep looking, over time, in general, if you take the-- if you take like a rolling average, in general, the model gets better and better and better. Obviously, we only trained this for two hours and fifty minutes.

[2:19:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8373s) You know, if you train it for twenty days, it might actually do very well. Um, but remember, this is a free Colab GPU. Um, so in general, remember, so like the goal is, the goal of GRPO is suddenly we see a good answer with a good reward.

[2:19:50](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8390s) We want to maximize that. And that's the whole point of GRPO. And it, it's, it's nothing fancy. It's just like by luck we see it, and we just wanna maximize it.

[2:19:59](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8399s) We can also see some output from the model. Right, at the very beginning, right, at the very beginning of the model... Let's see. Um, where is it? An example.

[2:20:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8408s) Compute the number of positive integers that, that divide at least to a blah, blah, blah, some question. And then it does some reasoning trace. Remember, we already fine-tuned it a little bit.

[2:20:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8417s) So it does something, right? It does something. But the answer, it just goes on and blah, blah, blah. It just blah, blah, blah. It just keeps going on, blabbering on.

[2:20:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8425s) Um, but then if you look at the actual answer, um, where is it?

[2:20:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8429s) If you keep-- Okay, there's a lot. Um, we print out every single-- We print out a lot. Okay, it just keeps... Okay, whatever. It keeps going on and on and on.

[2:20:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8437s) Um, this is the output of the GRPO algorithm. And you will see over time, if you inspect this, you will see that the model actually gets better and better and better.

[2:20:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8445s) Um, for-- This is an example, right? Let's say we ask the model, what is the square root of one hundred and one, right? It's n- we don't just say, what is the square root of one hundred?

[2:20:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8453s) That's just ten. We say, what is the square root of one hundred and one?

[2:20:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8458s) If you do not train the model, this is what you get. It will say answers, education, math and arithmetic, what is the square root of one hundred and one, Wiki user.

[2:21:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8466s) Ooh, Wiki user. [laughs] This is what it actually will say, right? That's actually what it will say. Does, do... Where do you think this data comes from? Does anyone know?

[2:21:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8473s) Can you take a guess where do you think this data comes from? Probably Wikipedia, right? So if you ask the question, what is the square root of one hundred and one, it doesn't do anything, right?

[2:21:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8482s) Remember, this is the base model. The base model is useless, right? You're not gonna get... It's not gonna answer the question.

[2:21:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8489s) But after we do GRPO, right, what is the square root of one hundred and one? We ask the question again. It says, "Okay, so I need to find the square root of one hundred and one.

[2:21:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8499s) Hmm, let me think. I remember that the square roots of numbers between the perfect numbers are ra- rational, blah, blah, blah, blah, blah, blah, blah." Right? It just says blah, blah, whatever, some whatever, and it says solution, ten point...

[2:21:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8509s) Right here. Solution, 10.049875. I think that's correct. I don't know if that's correct, but probably it's very close. And so the goal of... So the whole point is GRPO allows you...

[2:22:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8521s) The GRPO algorithm produced all of this, right? This reasoning trace. In the olden days, you actually have to have a human write all of this, and then you have to fine-tune the model.

[2:22:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8534s) GRPO, you skip. You don't need to make this anymore. It's automatic. Right? That's the trick of GRPO and reinforcement learning. All of this reasoning phase is automatic, totally produced from nothing, and i- in the end, it gets a solution.

[2:22:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8548s) Question.

[2:22:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8548s) Yes.

[2:22:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8548s) You had that seven thousand rows-

[2:22:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8551s) Yes. That's the trick. If you do the base model... The trick of doing this is if you just do the base model, go into this phase, you will still get this, but it'll be too long.

[2:22:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8560s) I see.

[2:22:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8561s) Otherwise, you'll wait there for, like, twenty days. And for demonstration purposes in the Colab, you have to do the supervised fine-tuning step. That's the trick.

[2:22:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8567s) Okay.

[2:22:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8568s) Yeah. Y- yes.

[2:22:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8569s) What is the advantage of doing this seven thousand examples fine-tuning versus using a instruct model out of the box?

[2:22:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8576s) You can use an instruct. We actually have notebooks for that. So if you go to GRPO in general, um, we have notebooks for using instruct model. Okay, the internet's very slow.

[2:23:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8586s) Um, GRPO, we actually have other notebooks. For example, if you use Llama three point two three billion, that is using instruct model. You don't need to use a base model, but we showed that you can use a base model.

[2:23:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8597s) Um, yeah, you can use... I suggest people to use instruct. Um, you sh- probably shouldn't use base. It's all about efficiency as well. Um, yes.

[2:23:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8604s) Can you quickly touch on the KL divergence, so, like, using GRPO with beta equals zero?

[2:23:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8610s) Sorry, what? What did...

[2:23:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8612s) You mentioned the KL divergence-

[2:23:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8613s) Yes, yes

[2:23:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8614s) ... along with drifting away from the original.

[2:23:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8615s) Yes, correct.

[2:23:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8616s) Can you talk a little bit about, like, why using that or putting beta equal zero so you get, like, a non-KL divergence GRPO?

[2:23:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8624s) Yes. So the goal of KL divergence is you want the model not to stray too much away from the original model, right? KL divergence is... I shouldn't say distance, but KL divergence is like a distance between the, the current model, the current model that you're training, and the previous, very, very, very beginning of the model, right?

[2:24:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8642s) And so essentially, if the model is too far away, your KL divergence will be very large. Right? If you look at the plot... Uh, where is the table? Uh, I'll scroll up a bit.

[2:24:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8651s) Um, right. Which, which one is the KL divergence? Oh, here. This is the column, right? This column is a KL divergence, um, column. Over time, it should get larger and larger and larger over time, right?

[2:24:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8662s) The numbers should get larger and larger and larger because the model is straying away from the fine-tu- uh, the original model. If you set the beta to be zero, then you remove this term.

[2:24:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8672s) Yeah.

[2:24:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8673s) Maybe this might make the capabilities of the model more, maybe, because you're essentially f- not forcing the model to be as close as possible to the base model.

[2:24:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8682s) Active area of research. So yeah, some people might set it to zero, some people might not set it to zero. You know, I, I think it's zero point zero f- I think the default is zero point zero five or zero point zero three.

[2:24:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8692s) It's that.

[2:24:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8692s) Yeah.

[2:24:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8693s) Okay. Any other questions for... Yes.

[2:24:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8696s) You just took the, um, what you did, the s- the seven thousand rows or whatever. Um, where between the gibberish to, uh, the proper reasoning would it happen? What would the output look like for the same question if you did it right then before doing any GRPO?

[2:25:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8712s) So for fine-tuning... Actually, fine-tuning is actually very helpful already. Um, where is the loss? Where is the loss? The base model... So the base model already is very bad.

[2:25:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8720s) Um, if you do, uh... Here. There's a loss. There's a loss. This is using the fine-tuning step, the pre, the priming stage, right? You use, like, a data set to firstly prime the da- to prime the model.

[2:25:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8731s) The loss does decrease. Remember, if you see a loss of zero point six four, that's good. Um, if you see a loss higher than thirty, definitely something's wrong. Um, higher than three is very bad.

[2:25:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8740s) Um, you can see the loss definitely decreases over time.

[2:25:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8743s) Right.

[2:25:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8743s) So yes, doing the fine-tuning stage does teach the model a little bit to do reasoning, and it learns how to do some stuff. Also, a good, a very interesting, um, fact is we used DeepSeek-R1, some of the reasoning process, a- to do the fine-tuning step.

[2:26:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8761s) And interestingly, if you just call the model without doing GRPO, it kind of does reasoning already by doing seven thousand examples, right? It already says... Remember the question was, um, "What is two plus..."

[2:26:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8774s) Oh, wait. This is just a general question, right? It kind of learns how to do reasoning somewhat, but it's not perfect. And so the goal of GRPO is to forcibly make it perfect.

[2:26:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8784s) Okay, not perfect, but as much as possible. Um, so actually, the fine-tuning step already kind of learns a little bit.

[2:26:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8792s) Is the seven thousand the minimum examples that require the-

[2:26:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8797s) No, we... No. Actually, you don't need to use seven thousand. I think I only used...

[2:26:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8803s) I think I used one hundred and eighteen.

[2:26:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8805s) Oh.

[2:26:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8805s) It's... So it's, uh, uh, two training epochs. I think it's... Yeah, it's one hundred and eighteen. I only use one hundred and eighteen rows. You don't need to... You can use ten rows.

[2:26:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8815s) You can use... Yeah, use as less. You must use more than three rows, though, um, because when you do LoRA, the gradients become, are zero, so you must use more than three.

[2:27:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8823s) But l- but anything more than three is fine

[2:27:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8826s) Yeah, so even if you use 118, it does fine. Um, yeah.

[2:27:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8832s) Yes.

[2:27:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8832s) Are there any things to consider if you need to scale this training for-- to start with the bigger base models, like, uh, apart from, uh, taking a bigger GPU, are there any tricks or strategies?

[2:27:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8845s) Do you mean, like, a small model versus a big model? What's the difference?

[2:27:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8848s) Um, can you, uh, tell any tri-tricks if you want to do this training on a bigger base model?

[2:27:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8853s) Oh yeah, go ahead. You can, you can take the notebook. You will need a better GPU though. Take the notebook, edit,

[2:27:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8861s) edit this here. Not four, you can do 14 billion. Wait, I think there's a 14 billion, I think. Or is it 12 billion? I can't remember. You can do whatever you like.

[2:27:48](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8868s) You could even do, you know, Llama 3.3, 70 billion. I don't know, up to you. Um, do whatever you like, and... But the goal is, for a Colab demonstration, because it's a small GPU, I use, like, a small model.

[2:28:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8881s) Um, we actually have notebooks for free Colab which fits 14 billion. Um, so Phi-4 14 billion actually fits in a free Colab. Um, so you can do big models in a free Colab.

[2:28:11](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8891s) Um, Kaggle. Again, I said Kaggle, use Kaggle, free GPUs. Um, there are like no-- So essentially, this whole page has, like, notebooks. Uh, where's Kaggle? Uh, Kaggle. Kaggle has, like, notebooks for GPU as well.

[2:28:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8902s) Um, so you can do whatever you like for large models. Um, yeah.

[2:28:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8905s) Do you have examples on sampling and training, separating them on different machines?

[2:28:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8911s) Oh, do you mean, like, for vLLM rollouts, like... Oh, so the trick, what we do is you-- we co-locate. So you use the same machine for inference and fine-tuning, and the trick is you can reduce memory usage because you're sharing the vLLM weights.

[2:28:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8923s) So some other trainers, like VERL and TRL, you do have to put the inference on another server, and then your training is, like, a separate server, and they have to do communication.

[2:28:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8931s) We don't-- There is no communication for us. There is none. So we do s-- It's very close to asynchronous training. Nearly no delay in training.

[2:28:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8938s) But yes, we d-we don't support it yet, but we do plan to support, like, you know, larger training runs. Um, yeah.

[2:29:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8946s) Y-yes.

[2:29:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8947s) I have a quick question. [clears throat] What's the TPU, uh, roadmap look like for Unsloth?

[2:29:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8954s) Yes, people have asked that. No roadmap. [laughs] I don't know if we're gonna support it. It's a bit more complicated. You could use, I think, XLA. Like, they, they do have PyTorch converted down to TPU, so maybe it might work.

[2:29:24](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8964s) I don't know if it works. I've never tried it. Um,

[2:29:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8969s) maybe later. Um, yeah. Maybe later.

[2:29:32](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8972s) That's a valid answer.

[2:29:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8973s) Okay. Yeah. Yes.

[2:29:34](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8974s) Just a follow-up. Uh, what's the reason why we chose the base model instead of the instruct model?

[2:29:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8979s) Oh, you don't have to. You, you... The, the whole point, the, like, this thing, um,

[2:29:46](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8986s) uh, here, right? We chose the base model because you can show that you can do a base model going to the green dot. But then, unfortunately, in the Colab, we do have to do some supervised fine-tuning.

[2:29:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8997s) Otherwise, you'll wait there forever. The reward, again, will be zero, zero, zero, zero, zero. We just want to... Remember, all of AI is about efficiency and speed, so we just wanna showcase, okay, you do need to do the light blue step.

[2:30:09](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9009s) You still need to do the supervised fine-tuning step. Um, yeah, yeah.

[2:30:13](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9013s) So we need to construct model with APPs to do that?

[2:30:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9016s) Oh, no, you don't need to. You can take an instruct-- So the notebooks over here, so for example, if you go to the, uh,

[2:30:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9022s) the Llama 3.2 three billion notebook, we don't do any fine-tuning step at all. You skip directly because it's an instruct model already. It already learns how to do chat.

[2:30:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9031s) It already learns how to answer some questions. You can skip directly to GRPO, um, if it loads. Um, but yes, the notebooks... Oh, okay. You'll have to wait for it to load.

[2:30:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9041s) Um, whatever. [laughs] The internet's very bad. Um, it is loading. Um, yes. Any other questions?

[2:30:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9051s) Oh, over here.

[2:30:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9051s) Yes.

[2:30:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9052s) Over in the REINFORCE algorithm, you had the log probability of a state-- or no, of an action given a state.

[2:30:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9058s) Mm-hmm.

[2:30:58](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9058s) Is that happening inside the sampling model, or is that in the notebook happening?

[2:31:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9062s) Oh, the, the, the algorithm itself for GRPO? Oh, it's like behind the scenes. Like-

[2:31:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9066s) Yeah. Is that happening over in the G-GRPO trainer?

[2:31:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9070s) Yes, it's inside the training itself. Like, somewhere in the code, somewhere it does that.

[2:31:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9074s) It's figuring out, like, what is the probability of a given token versus all the tokens?

[2:31:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9078s) Oh, y- the calculation is inside the trainer. So, like, somewhere, you know, on the GPU, you're doing this calculation. But you do get the probabilities. Remember the language model, you get the probabilities already.

[2:31:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9087s) Yeah.

[2:31:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9087s) You just get the reward function, and you just wanna maximize it. So...

[2:31:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9091s) So do you, do you take the logits that come out of the large language model and turn them into pseudo probabilities, and then just assume that's the distribution?

[2:31:38](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9098s) I think so. Yes, that's correct.

[2:31:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9100s) Okay.

[2:31:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9100s) I think that's exponential of... Yes, I think that's correct. There is... If you go to, like, the code, there is, like, some derivation for it. But yes, you're correct.

[2:31:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9107s) Any... Oh, okay. The notebook loaded. But yes, there is another notebook which does the instruct here, right? There is the instruct model. And there is no fine-tuning step at all.

[2:31:57](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9117s) It just does the reward function, um, and stuff like that. Um, Will's notebook, for example, is also very good. So, like, if anyone wants to check other notebooks out, Will's notebook, um, also utilizes, I think, also the instruct model and then does GRPO.

[2:32:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9130s) Um, okay. The GR-- Okay, kind of time is running out, but okay, technically, the GRPO for-- portion is done. [laughs]

[2:32:20](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9140s) Oh, there's actually more portions. Um, I will have to breeze through them. There's only ten minutes left. Um, whoops. Um, any other... I, I will take questions at the very end.

[2:32:29](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9149s) Anyways, I'm gonna stay here anyways afterwards. Um,

[2:32:33](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9153s) quantization. We'll now sw-shift over to quantization. Um, so I don't know if you guys know about the DeepSeek-R1 1.58-bit quants that we did, um, but you can essentially download these models.

[2:32:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9164s) DeepSeek-R1 is seven hundred and thirty, I think seven hundred and thirty GB. You can quantize them down to one hundred and forty GB, um, without that much loss in accuracy.

[2:32:53](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9173s) Okay. There's obviously loss in accuracy, but the trick is you can quantize them down to be very small, and miraculously, they work.

[2:33:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9182s) Um, Llama 4 Scout, for example, right? You can't really see the accuracy plot. Um, the smallest number is eighty percent accuracy on MMLU five-shot, eighty percent. And the highest accuracy is eighty-one-point-something, right?

[2:33:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9195s) So it's actually only one percent difference. And the one on the left is a one-bit quant. It's very small. It's tiny in comparison to the full precision like float eight.

[2:33:27](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9207s) And so essentially you can make the model eight times smaller and you only decrease accuracy by one percent. Um, so that's very interesting. And so essentially we showcase that you can actually quantize the MoE layers, the mixture of experts layers, very heavily, but you must leave the attention layers, the shared experts, and other layers in higher precision,

[2:33:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9227s) and that's called-- that's what we call the dynamic quantization methodology.

[2:33:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9231s) Um, if you see there was like a benchmark of Llama 4 Scout, for example. Um, if you use a two-bit, a two-bit quant, it actually gets high accuracy than other, other full precision, um, providers, which is very interesting, right?

[2:34:07](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9247s) So like, for example, the two-bit quant gets, um, seventy-three percent accuracy, and then other inference providers get sixty-five percent accuracy, sixty-seven, right? There is a very large difference. And so the...

[2:34:18](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9258s) Okay, there is like some bugs in the models and there's maybe they quantize it incorrectly, but the goal is to show that if you quantize the model down to be very small bits, it still works.

[2:34:30](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9270s) We showcase this with an example. For example, if you take a vision model like, um, Qwen seven bill-- uh, Qwen two billion. Um, if you naively quantize all the layers to be four-bit, right?

[2:34:40](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9280s) You ask the model, "What does this image show?" It will say, "The image depicts a vibrant and colorful scene of a coastal sc- area," which is totally wrong, right?

[2:34:49](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9289s) The answer should be, "The image shows a train traveling on tracks," or something like that, right? If you quantize everything to four-bit, it's one point three six GB, but it's definitely bad.

[2:35:01](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9301s) So the trick is you must quantize some layers to be-- You must leave some layers to higher precision, and you only need to increase it by five hundred MB also to one point eight GB, and it works.

[2:35:12](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9312s) The image shows a train traveling on tracks. It suddenly works.

[2:35:16](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9316s) But the question is which layers do you not quantize? That's the question, right? Which layers? You could do an exhaustive search, right? You can check, oh, let's not quantize layer zero.

[2:35:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9325s) Let's check layer one, layer two. You're gonna check every single one, but it'll take forever. So definitely don't do that, right? You have seventy choose one or something. Seventy choose one plus seventy choose two.

[2:35:35](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9335s) Horrible, right? And remember, all of AI is about efficiency, so don't do that. The trick is you can check the activation quantization error and the weight quantization error, and you will see these large outliers.

[2:35:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9347s) For example, for Qwen, if you quantize the first few layers, it's extremely bad. So you must leave the first few layers not quantized. And also, this gigantic jump for the weight quantization error, this means you probably shouldn't quantize that layer as well.

[2:36:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9362s) There are some other plots that we show. For example, for Llama 3.2, it's interesting. All of these graphs are very different from each model. Um, you will notice Llama 3.2 has these weird, you know, continuous spikes.

[2:36:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9374s) Um, it's because they use attention, and then they put the attention back to the vision module. I think every single three-- I think it was every single three layers.

[2:36:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9381s) So every single three layers, it has these big jumps. Um, this means you should not quantize those layers.

[2:36:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9388s) Pixtral, for example, is also a different graph again. Um, Pixtral seems like you can't quantize many layers, unfortunately. Um, and so, like, the whole vision module must not be quantized.

[2:36:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9401s) There is a very popu-- uh, there is a very important paper talking about like, you know, why-- which layers you should quantize and which layers you should not quantize.

[2:36:47](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9407s) It's called the Super Weights paper. Um, you, you guys definitely should read that. Essentially, it says that in all language models, the first few layers of the down projection, there is a very, very, very important number in one of the numbers, one of the numbers in the models.

[2:37:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9422s) Very, very, very important. And you should never quantize it, ever.

[2:37:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9426s) But the trick is... The, the interesting finding is it's not actually a very large number. So there is a trend in the-- There is a trend in, um, language model space where people think that you should not quantize outliers.

[2:37:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9439s) The problem is, you know, these models have these big outliers. Like, suddenly in the model, there's like this big number, like three thousand, and if you quantize it, it essentially ruins the model.

[2:37:28](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9448s) But actually, this paper shows that it's not actually the outliers that are the problem. These numbers could be very small, and if you look at the plots, if you remove-- if you select these numbers, and if you make them zero,

[2:37:41](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9461s) the accuracy dr-- uh, the accuracy decreases dramatically. Um, and so, like, you should see, like, for example, if you remove one of the numbers, um, you know, the activation value totally decreases.

[2:37:52](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9472s) Very bad. They have very large activation values, and then if you remove them, it's very, very, very, very bad. Um, there is another trick that you can do. If you have a model that has seven billion parameters, make every single number go to zero.

[2:38:06](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9486s) The first parameter, make it go to zero. Check accuracy. The second number, make it go to zero. Check accuracy. The third number, go to zero. Check accuracy. You can do this seven billion times, and then you can see which number is the most important.

[2:38:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9497s) You could do that as well. Um, but remember, AI is about efficiency. Very not a good idea. Um,

[2:38:25](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9505s) more later research, for example, the new Blackwell chips, um, instead of doing a quantization to like one bit, two bit, three bit, four bit, NVIDIA chips also have this new architecture, this new format called FP4 or MXFP4.

[2:38:39](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9519s) Um, and essentially this is float four. Um, and float four is ver- it's, it's most likely going to be very used a lot in the future. Um, and then there's these like new formats for quantization as well, which, which essentially allows you to train models in very low precision.

[2:38:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9536s) I also made this plot, um, going from float thirty-two... So the question people always ask is, "Why is GPUs getting faster and faster and faster?" My take is actually this year is probably the last year you're gonna get a GPUs that is actually faster.

[2:39:08](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9548s) There is no more faster GPUs. Why? Because the majority of GPUs getting faster is because of numerical precision. From float thirty-two to float sixteen, you get five times faster.

[2:39:19](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9559s) Why? Why is it five times faster? Because, because, um, the calculation of faster is when you use transistors, it's the exponent plus the mantissa squared, right? In float 32, you have to use 23 numbers for the mantissa, and 23 squared is very large.

[2:39:36](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9576s) Float 16, you reduce the mantissa to 10, and that is why you get five times speed up from float 32 to float 16. It's because the number itself is getting smaller.

[2:39:44](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9584s) The representation inside the models for each of the weights is getting smaller. And then we moved from float 16 to be bfloat16. It is again maybe around two times faster than float 16.

[2:39:56](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9596s) We then have float 8. Um, float 8 is even more faster, um, you know, uses even less space. Um, but then there is a problem. Float 4, we get to float 4, and it's around two times faster than float 8, around.

[2:40:10](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9610s) Um, the problem is, what's next? Do we go to float 2, float 3, float 1? You know, I, I... There's-- You can't push anymore in terms of numerical precision.

[2:40:22](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9622s) There is not much more to go in terms of that space. And so, like, you can only get maybe 180 times faster than float 32, maybe 200 times faster.

[2:40:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9631s) But essentially, my take is float 4 might be the final float that's getting faster, you know, the final, um, precision, numerical precision. And in the future, GPUs are not gonna get faster.

[2:40:42](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9642s) Um, so maybe if, you know, people wanna buy Blackwell GPUs, that's probably, you should probably buy them. It's most likely not gonna get faster anymore. Um, that's kinda my take.

[2:40:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9651s) And also, for... Okay, I was gonna talk about kernels and stuff, but I don't think so I have enough time. You must use torch.compile. You know, every single function that you see, wrap it in torch.compile, try it out.

[2:41:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9662s) You know, like I, I always tell the PyTorch team, "Please make it by default." You know, definitely use torch.compile. Um, why? Because it makes your training faster sometimes, only sometimes, um, [chuckles] not all the time.

[2:41:14](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9674s) It reduces memory usage most of the time. If you see bugs, they'll probably fix it. Um,

[2:41:21](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9681s) but remember, torch.compile is not as easy as you think. You don't just do torch.compile the model. There is actually many options you can tune, right? I just listed a few options.

[2:41:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9691s) Um, this is, this is literally just a few. There is, like, ten more pages of options. I'm being serious, ten more pages you can tune. Imagine if you can, like, use torch com- torch.compile and tune every single one.

[2:41:43](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9703s) And that's why I highly suggest people to use torch.compile more effectively. Um, it's probably the biggest thing that can change your entire, you know, training run, um, make it more m- more memory efficient, make it faster.

[2:41:55](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9715s) So definitely look through this. Um, okay, so in general, yes, thank you. Definitely star us on GitHub. Um, join our Discord if you wanna have any questions on RL and stuff.

[2:42:05](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9725s) Um, we have a website as well. Um, and finally, we have stickers. Um, yes, there are some limited time stickers as well that we have somewhere, I think over there.

[2:42:15](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9735s) Um, and remember, if you have any questions, I'm still gonna stay around and ask. Um, yeah. Thanks a lot. [applause] [upbeat music]
