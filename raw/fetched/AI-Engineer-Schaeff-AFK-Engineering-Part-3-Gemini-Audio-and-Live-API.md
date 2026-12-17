---
title: "AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind"
description: Google 工作坊示範如何以語音修正訂單、在對話中執行背景工作，以及在播放前確認輸出
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/G1vNAkHrKIQ-afk-engineering-part-3-gemini-audio-live
published: 2026-12-10
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=G1vNAkHrKIQ)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-52d42c85c8b3b9856cc0&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Thor Schaeff shows how a voice note can become an instruction for a remote agent, how Gemini Live can keep talking while a tool works, and where a conventional speech pipeline still gives engineers more control.

![](https://i.ytimg.com/vi/G1vNAkHrKIQ/hqdefault.jpg)

## Slide chapters

31 slide and demo groups · Timestamps are approximate.

![Speaker portrait above Thor Schaeff’s name and Google DeepMind developer experience role, with a QR code on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/c87c03b7bad58a0b7cd8787545234855128e631c17f87fc9918a102cf03403ab.webp)

Thor Schaeff — Developer Experience, Google DeepMind 0:19 Thor Schaeff works on the Gemini API’s developer experience at Google DeepMind. He focuses on helping developers understand audio recordings and generate speech and music.

![The workshop title and presenter’s name appear on a dark background beside a large QR code for the presentation materials.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ecfbb50ed9cba2e5b84c3367fc91b4a944ef771ad1e66d88fc631d2553e6b83.webp)

What’s New in AI Audio? at Google DeepMind 1:51 Thor Schaeff focuses on how developers can use Gemini to control remote agents by voice. The QR code in the upper right leads to his slides, including the audio demos and apps.

![The multicolored Gemini symbol and the words Gemini 3.5 Transcribe are centered on a pale blue and cream background.](https://assets.ai.engineer/sites/aiecode2025/sha256/cabb82973f01db6d074c2058790f21cd845a5fd81b2214a27b4439d87d52e621.webp)

Gemini 3.5 Transcribe 3:28 Thor Schaeff introduces Gemini 3.5 Transcribe, which he says can transcribe speech verbatim and reason about what’s being said in real time.

![Two panels introduce Verbatim Mode, which preserves utterances and hesitations, and Smart Transcription, which removes filler words and supports formatting and voice edits.](https://assets.ai.engineer/sites/aiecode2025/sha256/51264d4e4e717f5e96fccaeac7eb0a68b836110d1f24a52d82d1b596bb0bab2b.webp)

Verbatim and Smart Transcription modes 4:53 Thor Schaeff sets up a side-by-side test with a coffee order he keeps changing. Verbatim Mode preserves every hesitation and highlights filler words. Smart Transcription removes fillers, formats the text and lets him edit by voice.

![The 46-word verbatim transcript retains changes from coffee to a latte, soy to almond milk, and ice to hot. The 20-word smart transcript gives the final order for a large hot latte with almond milk.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2c89a2f5dae2c530c7e5d269b307769b536c6f4c08a6f4c19febd8c0a4ce4e0.webp)

Smart Transcription resolves a revised coffee order 5:15 Schaeff asks for “a lot of ice” and then says “I want it hot.” The 46-word verbatim transcript keeps both requests. Smart Transcription applies all three corrections in 20 words, leaving a large hot latte with almond milk.

![Side-by-side verbatim and smart transcripts show multiple spoken corrections condensed into a medium iced latte order with oat milk, caramel and no ice.](https://assets.ai.engineer/sites/aiecode2025/sha256/03c47344e27d052dd0ff70204043ca1632bbe1886f1e05b1c4b9d19350844547.webp)

Gemini 3.5 Live Transcription Comparison 6:21 In the 46-word verbatim transcript, the speaker asks for light ice, then regular ice, then none. Smart Transcription folds the corrections into a 16-word order for a medium iced latte with oat milk, two pumps of caramel and no ice.

![A blue and cream title slide introduces Gemini 3.8 Flash TTS and 3.8 Flash-Lite TTS above the Gemini logo.](https://assets.ai.engineer/sites/aiecode2025/sha256/f6faf4d592c2495602786342b586137d062af77034c6efa2afd957fe99dd3930.webp)

Introducing Gemini 3.8 Flash TTS and 3.8 Flash-Lite TTS 7:30 Thor Schaeff shifts from transcribing voice notes to generating speech. The promo illustrates how delivery can change with a second take that adds a rhythmic “da-da-da-da” to the voiceover.

![Artificial Analysis bar chart comparing 17 speech models by the percentage of highlighted English spans judged correctly pronounced. Gemini 3.8 Flash TTS leads at 89.5%, followed by Gemini 3.1 Flash TTS at 88.2%.](https://assets.ai.engineer/sites/aiecode2025/sha256/d67cc1c442445faf0ed9498486f3b7cecb8b7afef26cfa5378cccefaa03f973d.webp)

English Pronunciation Robustness 9:22 Gemini 3.8 Flash TTS led all 17 models in Artificial Analysis’s English pronunciation test. Human reviewers judged 89.5% of its highlighted spans correctly pronounced, compared with 88.2% for Gemini 3.1 Flash TTS and 87.4% for Gemini 3.8 Flash-Lite TTS.

![Voice Design form with Velvet Anchor in the name field, an active description field, prompt improvement and generation buttons, and an empty panel for three audition takes.](https://assets.ai.engineer/sites/aiecode2025/sha256/60b5f50ead89ac9dce32715aeccd18cec2e2c051df39fb35671145480a53acd4.webp)

Designing a Custom Voice with Gemini 3.8 Flash TTS in Google AI Studio 11:07 Schaeff chooses Voice Design to create a voice from a written description without supplying a recording. He names it Velvet Anchor, and the preview panel says he’ll get three takes to audition.

![Google AI Studio confirms that Velvet Anchor 2 is ready and offers buttons to use the voice, copy its ID or create another voice.](https://assets.ai.engineer/sites/aiecode2025/sha256/596c081c9c526c7986c27441594c20db1a30f0d5c94bcc667bf00fe99c5fda8c.webp)

Custom voice ready for use 13:24 Google AI Studio confirms Velvet Anchor 2 is ready. You can use it in the text-to-speech composer or copy its ID to generate speech with the Gemini API. The voice ID is tied to the API key used to create the voice.

![Antigravity IDE displays the review agent’s instructions for voice responses and written review sections, with a terminal below and a troubleshooting conversation on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/08ccd6ca01787bb8a97fa7672aa71917c59d31c14c0bf74ebb5bda4707226559.webp)

Review agent instructions and voice workflow 13:56 Schaeff shows how the gemini-api-dev skill gives the PR reviewer a voice. The agent runs voice\_notes.py to speak a short summary, then returns the full Markdown review with test evidence, risks and a verdict.

![The voice-note Python script and server terminal appear beside a conversation describing a failed voice-note upload and changes to sandbox provisioning and file transfer.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c0fde3580b7d5ed06307e8241ba961b0e7d90196d78672b123ec1af5c4891d7.webp)

Troubleshooting voice-note uploads to the agent sandbox 14:27 The voice note failed before transcription. The IDE chat reports that gemini.ts now starts a sandbox through the Interactions API on the first voice turn, then uploads the audio in a single binary PUT with its MIME type.

![Python code constructs a transcription request with base64-encoded audio and a MIME type. The transcription configuration is highlighted, with its mode set to smart.](https://assets.ai.engineer/sites/aiecode2025/sha256/daac11dae06c2a6e0245fbc077fef57b5761957c89b7b06eec389407c0aaa576.webp)

Configuring smart transcription for voice notes 14:51 Schaeff’s managed agent can’t process audio directly. His Python script pairs the base64-encoded voice note with its MIME type and sets Gemini’s transcription mode to smart. The agent can then read the transcript.

![Google AI Studio confirms that Velvet Anchor 2 is ready and offers options to use the voice, copy its ID or create another voice.](https://assets.ai.engineer/sites/aiecode2025/sha256/f552edded373b1cd7e15c2f6764d1941155eb280c2a75ed1b7a322865e2d5a4c.webp)

Custom Voice Creation Complete 15:55 Google AI Studio confirms that Velvet Anchor 2 is ready to use in the text-to-speech composer. Schaeff explains how an agent could use separate skills to transcribe incoming voice notes and generate its own.

![A black slide with large cream lettering reads Native Audio / Multimodal Realtime, alongside conference branding and a presenter inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/758a2aa41f86ca8dd053405452fe286a423a900f63a4d4cb6c7d4ff08325db48.webp)

Native Audio / Multimodal Realtime 16:34 Gemini 3.8 Live powers voice conversations in the Gemini app. Developers can use the Gemini Live API to send text, audio, and video in real time over a stateful WebSocket connection.

![Descending bar chart comparing speech-to-speech models across four weighted measures. Gemini 3.8 Live Extended Thinking (High) leads with 82.6.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3a0b8c5ca3f005712c24aaa4385deff6be449daf93cc98871aeed5a30eba23a.webp)

Artificial Analysis Speech to Speech Index 17:38 Gemini 3.8 Live ranks fifth at 76.0. Its Extended Thinking (High) variant leads the four-part index at 82.6, just ahead of GPT-Live-1 at 81.5. Schaeff cautions that the chart may omit newer models.

![Bar chart of human preferences in blind comparisons of speech-to-speech models with tool calling. Three Gemini variants lead with scores of 1096, 1083 and 1063.](https://assets.ai.engineer/sites/aiecode2025/sha256/fdb0f4a2425f342a04cb0baa1ad5f7096cbb3802895db5771e297e305b0d4610.webp)

Arena Preference Elo 18:33 Gemini took the top three spots in blind comparisons of speech-to-speech models with tool calling. Gemini 3.8 Live ranked second at 1083 Elo. Its Extended Thinking (High) variant ranked tenth at 990.

![Ascending bar chart comparing normalized hourly input audio costs on a 40-question benchmark. Gemini 3.8 Live has the lowest displayed cost at $0.84, and the highest cost is $10.75.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4fa0348838f357d2e199cee5d522c6f498447f154154c8391e49d6277f0ea0e.webp)

Cost per Hour of Input Audio (Big Bench Audio subset) 18:36 On Artificial Analysis’s 40-question Big Bench Audio subset, Gemini 3.8 Live had the lowest cost at $0.84 per hour of input audio. Extended Thinking raised that to $3.50, more than four times the cost.

![Google AI Studio screenshot with ai.studio/live above Talk to Gemini live, a QR code, and Talk, Webcam and Share Screen controls. The settings panel shows Gemini 3.1 Flash Live Preview.](https://assets.ai.engineer/sites/aiecode2025/sha256/8e92adb9899859b7ec7cf7bff1fd665ee3c352061ea3f78570445083ddd08b30.webp)

Try Gemini Live in Google AI Studio 20:55 At ai.studio/live, you can choose a voice and start talking to Gemini, turn on your webcam or share your screen. The playground shows Gemini 3.1 Flash Live Preview with Zephyr selected.

![Google AI Studio Playground shows Gemini 3.8 Live with screen sharing, webcam streaming, the Puck voice and medium media resolution.](https://assets.ai.engineer/sites/aiecode2025/sha256/c01acb59627b75779b10dd0c353d5a52495772d81fa405ab551c836660ae6b13.webp)

Getting started with Gemini 3.8 Live 21:22 The Gemini 3.8 Live playground has Puck selected for real-time conversations over voice, webcam or screen share. Schaeff explains that Live supported only prebuilt voices at the time of the demo, so he couldn’t use his custom voice yet.

![A live webcam preview shows the presenter in a blue shirt and cap. Gemini responds that it can see him and describes both items.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc94d0f2f9b4b12792d9a6755a470375db7890586a8347e58a80eea92435e5c6.webp)

Gemini Live describes the presenter’s clothing 22:09 Schaeff asks Gemini if it can see him. Gemini identifies his blue shirt and light blue baseball cap, both visible in the live webcam preview.

![The live conversation displays a German question and a German response describing Gemma as a family of lightweight open models based on Gemini technology.](https://assets.ai.engineer/sites/aiecode2025/sha256/1ec78fe5629efdd072d07ced1ac783aff7b0d6c7a5d87061a98343e4c7134f96.webp)

Gemini Live explains Gemma in German 22:28 Gemini Live reads “Gemma” on Schaeff’s shirt. He switches to German and asks what that means without repeating the name. Gemini answers in German, describing Gemma as a family of lightweight, open models built on the same technology as Gemini.

![The user mentions Sanskrit. Gemini replies in German that it also understands Sanskrit and asks how it can help. Both audio playback controls are visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/4bef026d212d1ffc1454a5226aafba4fbb921acf9ec5548f9a5d9ebf7077b76d.webp)

Gemini Live responds in German to a Sanskrit prompt 22:42 Google AI Studio transcribes Schaeff’s two-second prompt as “and Sanskrit”. Gemini Live replies in German that it understands Sanskrit too, then asks how it can help.

![Google AI Studio displays a Chinese request to switch from German to Chinese and a Chinese reply apologizing for the earlier German response. A control offers to start a new stream.](https://assets.ai.engineer/sites/aiecode2025/sha256/66f3d2ef56bec3574c7c52e526ae1d62fb73b302ed4bc4fdfbe769ca7fcece1d.webp)

Switching from German to Mandarin 23:51 The user asks to switch to Chinese. Gemini Live replies in Chinese and apologizes for answering in German. Schaeff explains that developers can define each tool once and let the model interpret requests across languages.

![The google-gemini/gemini-skills repository card describes skills for the Gemini API, SDK and model or agent interactions. It shows 8 contributors, 6 issues, 2,000 stars, 178 forks and a QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/917e919e1f73627089e58b9e6e5253d843447012fb6766284423317871cf4c0d.webp)

Gemini skills for API and agent development 26:14 Schaeff recommends installing gemini-api-dev in your coding agent. The google-gemini/gemini-skills repository includes Live API guidance for adding real-time conversations to an app.

![The word Music appears in large cream lettering against a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/d679d899becd5dbfa0b475d1dfb697dfac1ad06a7decd35ed8cc174b0d07bb83.webp)

Music 26:49 Schaeff introduces a closing demo of how to generate music with Lyria through the Gemini API.

![A neon-styled jukebox interface displays a record player, voice and text request controls, an empty session log and a QR code in the upper right.](https://assets.ai.engineer/sites/aiecode2025/sha256/53e604d4b854215d367479628e7f6144115ea86e853d010c4a78b5a19b7126dc.webp)

Live Jukebox powered by Gemini Live and Lyria 27:38 You can speak or type a song request to a Gemini Live DJ, which calls the Gemini API to generate music with Lyria. The session log is still empty, waiting for the first request.

![The jukebox shows a glowing record player and a listening indicator. One Japanese metal request appears in the session log with the status Cutting Vinyl.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5cd01a94d406f2d43b3833d834beb0bc701b9b8ab517c063a4eaf739a118ed8.webp)

Live Jukebox generating a requested song 28:50 Gemini Live keeps listening while an asynchronous API call to Lyria generates the requested Japanese metal song. The session log marks the track as “Cutting Vinyl...” while the conversation continues.

![Blue audio bars appear over the record player as the DJ responds. The session log lists one Japanese metal track marked Ready to Play with a play button.](https://assets.ai.engineer/sites/aiecode2025/sha256/9dcfa48bf97547e0ce6e99935d7a1d5986c5697553772cc260b3eb6d4a16f70b.webp)

Live Jukebox track ready to play 30:12 The Japanese metal track now has a play button and a green “Ready to Play” status. Blue audio bars across the record show the DJ responding while the finished song is available for playback.

![Live Jukebox powered by Gemini Live and Lyria shows a turntable, a Talk to DJ button and an empty session log.](https://assets.ai.engineer/sites/aiecode2025/sha256/62a2346b393d9111f4796b171e89985deb6abc88bc46d0c968984c0aa0373e53.webp)

Live Jukebox ready for a song request 30:34 The session log is back to zero tracks, and the jukebox invites a new voice or text request. Schaeff suggests using the same conversational interface to send coding tasks to a managed agent.

![A thank-you slide displays Gracias with flamingo and heart-hands emojis, Thor Schaeff’s portrait, his Google DeepMind Developer Experience affiliation and a QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/304166a94710b8a35813091c2e4dc797fa89e18b0742f80715b75625acd6ceb0.webp)

Gracias — Thor Schaeff 31:59 With his closing slide on screen, Schaeff answers a question about several people discussing a feature. He suggests having Gemini Live collect their input, then calling a tool to generate an implementation plan after the meeting.

At a glance

### Ideas worth remembering

- Smart Transcription resolves spoken corrections into an intended instruction. In the coffee order, almond milk replaces soy and hot replaces iced, while the latte survives both edits.
- Specify the language of a performance separately from its accent. Saving a designed voice returns an ID tied to its generating API key, and the Live playground demonstrated here required a prebuilt voice.
- A Live session can stay conversational while a remote tool works. The application starts the task and feeds progress back into the session so the voice can describe what actually happened.
- A cascade lets engineers benchmark and replace individual components. Its intermediate reply text also gives the application a chance to intervene before speech synthesis, a control that a simultaneous audio transcript cannot provide on its own.

01 [0:12 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=12s)

### Which version of the coffee order should the agent get?

![The 46-word verbatim transcript retains changes from coffee to a latte, soy to almond milk, and ice to hot. The 20-word smart transcript gives the final order for a large hot latte with almond milk.](https://ai.engineer/api/talk-essay-media/f2c89a2f5dae2c530c7e5d269b307769b536c6f4c08a6f4c19febd8c0a4ce4e0)

The customer changes their mind three times. Keep the latte, replace soy with almond milk and serve it hot. A verbatim transcript leaves the barista to work that out.

Give a remote agent a microphone and you inherit a problem familiar to every barista. People change their minds halfway through a sentence. A perfectly accurate record of everything they said can leave you with several contradictory instructions.

[Thor Schaeff](https://thorweb.dev/), who works on the Gemini API developer experience at Google DeepMind, starts with what **Gemini** can recover from audio. A recording can contain overlapping speakers, changes of language, local dialects and clues to how someone feels about what they're saying. For dictating work, one particularly useful capability is recognizing when a speaker has just corrected an earlier instruction.

Schaeff makes a point of being a nightmare for baristas. He orders a large coffee, changes it to a latte with soy milk, substitutes almond milk, asks for a lot of ice, then decides he wants it hot. Which of those details belong in the order? The AI Studio demo puts a verbatim transcript alongside **Smart Transcription** so you can compare the two readings of the same recording.

The verbatim side preserves every reversal. The intended drink is a hot almond-milk latte. Recovering that order takes more than deleting filler words. Almond replaces soy, hot supersedes the request for ice, and the choice of a latte survives both corrections. Smart Transcription applies that interpretation as the person speaks.

The same distinction matters when dictating a coding task. Antigravity accepts voice notes, and Schaeff sketches how to add that input to a managed agent of your own. A Telegram or WhatsApp integration could deliver the recording. Give the agent instructions and a script for calling the Gemini API, then use the Credentials API to make a Gemini API key available for transcription. The agent can work from the resulting instruction.

[2:12](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=132s) [2:42](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=162s)

02 [7:19 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=439s)

### Design a Buenos Aires radio host, then listen to the candidates

![Google AI Studio confirms that Velvet Anchor 2 is ready and offers buttons to use the voice, copy its ID or create another voice.](https://ai.engineer/api/talk-essay-media/596c081c9c526c7986c27441594c20db1a30f0d5c94bcc667bf00fe99c5fda8c)

Google AI Studio confirms Velvet Anchor 2 is ready. You can use it in the text-to-speech composer or copy its ID to generate speech with the Gemini API. The voice ID is tied to the API key used to create the voice.

For the trip back to the user, **Gemini text-to-speech** can turn the agent’s reply into a voice note. A short promotional reel demonstrates several ways to direct a performance. A plain introduction gets a more theatrical reading, a second voice gets a deeper register, and the saved voices take parts in a dialogue. The reel also presents replicating your own voice as a separate option with a verbal identity check.

A voice also has to pronounce the words your audience will hear. Schaeff points to tests of difficult words in English and discusses pronunciation in Mexican Spanish and Japanese. Then he opens the audio playground in Google AI Studio, selects the speech-generation model and chooses to design a new voice from a text description.

With Spanish among the languages suggested by the audience, he dictates a brief for a high-energy woman in her mid-twenties from Buenos Aires, with a local Argentine Spanish accent, hosting a morning radio show. He holds the `Fn` key to use Smart Transcription in the Gemini macOS app, then clicks Generate. What's missing from that otherwise detailed description?

The brief specifies the host’s accent. It leaves open which language she broadcasts in. Schaeff realizes he might get English with an Argentine accent. His verdict on the first preview is funnier still. He can't place it as either English or Spanish.

AI Studio offers three candidates. Schaeff likes the second one, and Spanish speakers in the room weigh in as he auditions the alternatives. The practical edit to the brief is small — specify that the show is **in Spanish**. The demonstration gets to a more promising voice by listening to the other candidates from the original generation.

Saving a voice returns a voice ID tied to the API key used to generate it. Subsequent [speech-generation requests](https://ai.google.dev/gemini-api/docs/speech-generation) can refer to that ID. If you want the remote agent to sound like the voice you auditioned, the credential it uses matters as much as the ID you give it.

[7:19](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=439s) [7:49](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=469s)

03 [13:55 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=835s)

### Put the audio scripts in the managed agent’s sandbox

There's a catch in the proposed voice-note integration. The managed agent in this session accepts text and images directly. Uploading an audio file into its environment makes the file available on disk, but the agent still needs a way to interpret it.

The environment is a Linux sandbox. That gives you somewhere to run the scripts, and the [Gemini API skills](https://github.com/google-gemini/gemini-skills) give the agent guidance on using them. Schaeff proposes two complementary operations.

- **Incoming voice note.** Upload the recording to the sandbox. A script uses the configured credential to request transcription through the Interactions API. Feed the resulting text to the managed agent as its task.
- **Outgoing voice note.** Give the agent a speech-generation skill. It can submit the reply text to the Gemini API with the saved voice ID and produce an audio file in the sandbox.

That design lets the agent keep working in text while the person at the other end exchanges recordings. A live conversation raises a different question. What happens to the conversation while the agent is busy?

[13:55](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=835s) [14:25](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=865s)

04 [16:24 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=984s)

### Keep talking while a second model reasons

**Gemini Live** maintains a session over a stateful WebSocket. An application can send text, microphone audio and video frames through the connection as the interaction unfolds. The model can return spoken audio in real time along with a text transcript. That transcript is available to the application even when the model handles the conversation directly in audio.

Would people prefer to talk to the version that can spend more effort reasoning? Arena Preference Elo measures human preferences in blind comparisons of voice agents. In the comparison Schaeff presents, the extended-thinking version of Live scores lower on preference than its standard counterpart. He cautions that the comparison may already omit newer models.

That's a result about which conversation people preferred. It leaves open why they preferred it. Schaeff suspects the way the models divide the work, and the difference is easiest to understand by following one turn that requires a tool.

- **A turn that waits.** The user speaks, the model reasons about the request and calls a tool. If the response needs the tool's result, the model may wait for it to finish before speaking again.
- **Extended thinking.** A native audio model handles the foreground conversation. It can delegate some reasoning to a text model running in the background and stay available to the user while that work proceeds.

A remote coding agent gives the application another way to do work concurrently. A function call can start a task in the sandbox. As the agent streams updates, the application can feed useful snippets back into the conversation. The voice can now tell you which file the agent is editing or which pull requests it found, even if the whole assignment is still underway.

[16:24](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=984s) [16:54](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1014s)

05 [21:19 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1279s)

### Read a shirt in English, explain it in German, switch to Mandarin

The first choice in [AI Studio’s Live playground](https://aistudio.google.com/live) exposes a limit of the earlier voice-design exercise. At the time of the demonstration, Live couldn't use the custom-designed radio host. Schaeff selects from the prebuilt voices and streams his microphone into the session.

A quick sound check gets a spoken reply. With the camera available, how much detail can Live pick up? It describes a blue shirt and a light blue baseball cap. Asked to read the shirt, it answers **Gemma**.

Schaeff switches to German and asks what that means. He never repeats the word. Live carries the reference over from the camera exchange and explains in German that Gemma is a family of lightweight, open models based on the same technology as Gemini. The visual input supplied the subject of a question asked in another language.

The Mandarin exchange is more revealing. Schaeff asks to switch to Chinese, and Live obliges, apologizing for its earlier German reply. He then asks whether it has eaten. The reply stays in Chinese but appears to ask whether they'd just agreed to speak Chinese and offers further help. Schaeff jokes afterward that a model doesn't eat. The language switch worked more convincingly than the answer to the follow-up.

For an application developer, the attraction is that the tools can stay the same across languages. Define a function once. The model interprets the user's request in the language they're speaking and maps the meaning onto that function. The Mandarin turn is a useful reason to test whether the intended action survives the switch, even when the reply sounds fluent.

[21:04](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1264s) [21:19](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1279s)

06 [24:36 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1476s)

### Connect the Live session to a remote coding agent

The [Gemini Live API examples](https://github.com/google-gemini/gemini-live-api-examples) include a direct client connection using an ephemeral token. A backend issues the short-lived credential, and the client uses it to open its own WebSocket to Live. The [raw WebSocket example](https://github.com/google-gemini/gemini-live-api-examples/tree/main/gemini-live-ephemeral-tokens-websocket) pairs a JavaScript frontend with a Python backend. The client can handle function calls as part of the session.

Schaeff points to real-time voice in Antigravity as an example of the experience, with availability depending on the account and location. To build it yourself, expose a function that can ask a managed agent to perform an action. When Live requests that function, the client's handler starts the remote task. The managed agent does the coding in its sandbox.

How does a file edit become something the user can hear while the conversation continues? Follow the return path from the sandbox. The application receives progress from the agent and puts it back into the active Live session. The foreground model can then speak about work that happened elsewhere. The model's own background reasoning and the application’s remote tool are separate paths, and a coding task needn't travel through the reasoning model to get started.

For help implementing the connection, Schaeff recommends installing the Live API development skill in the coding assistant you use, whether that's Antigravity, Claude Code or OpenCode. The skill helps the coding assistant build the integration. The running application still needs the function handler that actually starts work and returns updates.

### Where conversation, reasoning and sandbox work meet

**Client audio and video** Client application — Streams microphone audio, frames and text. Plays spoken replies.

**Gemini Live** Live session — Maintains the conversation on a stateful WebSocket.

**Background text model** Live session — Handles reasoning delegated by the native audio model in extended-thinking mode.

**Client tool handler** Client application — Calls the remote agent and feeds its progress into the Live session.

**Managed coding agent** Remote sandbox — Works in the Linux sandbox and reports actions such as file edits.

The audio connection stays open while Live can delegate reasoning internally or request an application tool. Only the tool path starts the remote coding task. Progress travels back through the application into the conversation.

Read the diagram as text
- **Client audio and video.** Client application — Streams microphone audio, frames and text. Plays spoken replies.
- **Gemini Live.** Live session — Maintains the conversation on a stateful WebSocket.
- **Background text model.** Live session — Handles reasoning delegated by the native audio model in extended-thinking mode.
- **Client tool handler.** Client application — Calls the remote agent and feeds its progress into the Live session.
- **Managed coding agent.** Remote sandbox — Works in the Linux sandbox and reports actions such as file edits.
- Client audio and video → Gemini Live: Streams audio, frames and text.
- Gemini Live → Client audio and video: Returns audio and transcript.
- Gemini Live → Background text model: Delegates reasoning when needed.
- Gemini Live → Client tool handler: Requests a function call.
- Client tool handler → Managed coding agent: Starts a sandbox task.
- Managed coding agent → Client tool handler: Streams progress and results.
- Client tool handler → Gemini Live: Adds updates to the conversation.

[16:54](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1014s) [17:23](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1043s)

07 [26:51 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1611s)

### A live DJ delegates a Japanese metal song to Lyria

The working demonstration of asynchronous tool use is a radio request show. **Lyria 3 Clip** generates short, 30-second pieces, and a separate Lyria model can generate full-length songs. Live Jukebox gives Gemini Live the part of the DJ and a tool that calls the Gemini API to [generate music with Lyria](https://ai.google.dev/gemini-api/docs/music-generation).

Schaeff opens the remixable AI Studio app and grants microphone access. The client connects to Gemini Live. The DJ greets the caller and asks for a mood, lyrics or a story. Schaeff requests high-energy Japanese metal about the AI engineers in San Francisco.

The DJ starts asking for names or technical jargon to put in the song. Schaeff cuts in with “No, just surprise us.” That settles the last open part of the brief. The DJ introduces the track, and the application starts an asynchronous request to Lyria.

When the music plays, Schaeff thinks it's a little light on bass. The vocals are in English, with lines about the Bay City, building the future and coding. The location and engineering theme made it into the lyrics. A request for a Japanese metal style had left the language of the lyrics open, much as the Buenos Aires prompt had left open the language of the broadcast.

For AFK engineering, the part to reuse is the handoff. The DJ can clarify the brief at conversational speed while a separate service takes responsibility for producing the artifact. Replace the music-generation request with a request to a managed coding agent and the same interaction could start a code change. The artifact produced onstage was the song.

[26:51](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1611s) [27:21](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1641s)

08 [31:20 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1880s)

### When should a meeting turn into an implementation?

The audience first asks about access to Carbon. Schaeff says it launched that morning and describes subscription-dependent access through Antigravity or pay-as-you-go access through the API. The workshop's own access was temporary, through the end of that day Pacific time.

A more ambitious proposal comes from someone who wants a roomful of people to discuss a feature while an agent builds it. The first problem is working out who said what. That's an audio-understanding task, and Schaeff suggests using Live to follow the different speakers. Then comes a product decision about when the discussion is ready to trigger a tool.

- **Plan at the end.** Collect information throughout the conversation, then call a tool to generate an implementation plan. Later corrections can inform the plan before any implementation begins.
- **Build during the discussion.** Let individual requests trigger changes as people speak. Schaeff recalls a front-end example in which asking for an input field makes it appear. Extending that behavior to a whole room negotiating a feature remains a proposal.

Another attendee wants to pay for a faster run when an agent is taking five to ten minutes. The team distinguishes Gemini API priority tiers, which can offer faster or more reliable access, from Antigravity's scheduling. They can't confirm a corresponding fast lane in Antigravity. Keeping a voice conversation responsive and cutting the time a coding job takes are separate engineering problems.

[30:18](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1818s) [30:48](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1848s)

09 [35:20 ↗](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2120s)

### When a cascaded voice pipeline still wins

The last question cuts to the architecture. Will full-duplex native audio models get fast enough to replace the cascaded voice pipelines engineers already know how to tune? Schaeff's answer turns on what you need to see and change while a response is being produced.

In a **cascade**, speech recognition produces text, a reasoning model works from that text and generates a reply, and text-to-speech renders the reply as audio. Each handoff gives you something to measure. You can benchmark a new transcriber against the old one while keeping the rest of the system fixed. You can then try a faster reasoning model without changing the speaking voice.

**Native audio** earns its place when conversational flow matters. Schaeff singles out the experience of hearing local slang understood and getting an answer in a familiar accent, using a Bhojpuri speaker as his example. He expects more fine-grained control over these interactions to become possible. For an enterprise application that needs to inspect every stage, his recommendation at the time of the talk is still the cascade.

Pressed on what remains beyond latency, he names observability, guardrails and tool-call reliability. Consider a reply the application shouldn't say aloud. In a cascade, the application can inspect the proposed text and rewrite it before synthesis. A transcript arriving alongside native audio tells you what the model is saying. It doesn't give you that same opportunity to change the words before the user hears them.

That's a useful way to decide where voice belongs in a remote agent. If the user wants to dictate a task and hear back later, a pair of scripts in the sandbox may be enough. If the user wants to interrupt, clarify and hear progress as files change, a Live session can stay open around the work. If every spoken reply must pass a check first, keep an editable text stage in the path to the speaker.

[36:07](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2167s) [36:35](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2195s)

### Resources

#### From the talk

- [Gemini Live in Google AI Studio](https://aistudio.google.com/live) Reference [21:04](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1264s)
	Try microphone and camera input in one session. Ask a follow-up in another language to see whether the model keeps the visual reference.
- [Gemini Live API examples](https://github.com/google-gemini/gemini-live-api-examples) Repository [Try it ↗](https://github.com/google-gemini/gemini-live-api-examples) [24:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1476s)
	Compare the Python SDK application, the direct WebSocket example using ephemeral tokens, and minimal command-line clients for microphone streaming and playback.
- Install guidance for the coding assistant implementing Gemini API calls, including Live sessions and the Interactions API.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=12s) I'm Thor. Uh, so I work with Ivan and, uh, Filip on the developer experience of the Gemini API. Uh, and I personally focus on, uh, a lot of the audio, uh, stuff. So that's audio understanding, um, audio, you know, generations of speech, music. Um, so it's, it's a whole entire kind of audio universe, I like to call it. Uh, so Gemini

[0:42](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=42s) Audio and, you know, Gemini in, in general, uh, what makes it really, really powerful is the multimodality of it, right? Um, so if you've had, you know, an image that you need to understand or, um, you know, audio files, like with speech, uh, that you need to understand, you know, generally all the kind of Gemini models you can, uh, you know, put in all your files, and you can reason over it. Um, you can reason over images, over vision,

[1:12](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=72s) um, you can reason over video,  uh, audio as well. It's, it's very good, you know, if you have overlapping speakers in, in an audio file as well. Um, but it also goes beyond kind of, you know, understanding just speech. So audio understanding, uh, also includes, you know, sort of emotion. How does someone say something? Um, you know, what languages are involved? Sort of different local dialects. And so, uh, Gemini is very powerful when it comes to, you know,

[1:42](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=102s) understanding different modalities, but also generating, um, different modalities.  Now, uh, I don't wanna go through kinda all of this. Um, there is a lot that goes into audio, and, uh, you can scan this QR code, uh, to get the slides, and all the slides have, um, kinda all my audio demos in there and all the, the applications. So, um, you can check that out in your, your own time. It's really cool. But, uh, there's a couple things that I, I wanna,

[2:12](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=132s) uh, focus on today, and that, um, you know, you can add into your remote agents as well, um, to actually go beyond text, right? Uh, nowadays, uh, if you've used, um, you know, modern applications, the likelihood that you can use a voice mode, uh, is pretty high. And so Gemini allows you to add a kind of voice and speech capabilities to a lot of your applications. Um, and you

[2:42](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=162s) can orchestrate it in a way as well with your managed agents that you, um, just learned about to build kind of these, uh, experiences where you can actually control, um, your agents, you know, with your voice. And I think this, this is really powerful because, you know, if you're still typing in twenty twenty-six, probably doing something wrong. No, I'm just joking. Obviously typing, um, especially, you know, in this room, if everyone was just shouting at their machine,

[3:12](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=192s) uh, it would be chaos. Uh, but that's generally what I do in the office, and all my colleagues hate me. Uh, but, you know, that's why we have noise-canceling headphones. So couple things, um, in terms of audio understanding. So audio understanding, uh, what's really cool is we have now Gemini 3.5 Transcribe. So this is Gemini-based transcription. And what's really cool with this is, uh, because it is, you know, Gemini-based transcription,

[3:43](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=223s) we can not only transcribe, um, you know, verbatim kind of what we're saying, but we can actually, in real-time, kind of reason over it. Um, and so this is a really cool demo that you can, um, try out. Uh, we, we can have a look at it as well. Uh, let me... One second.

[4:06](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=246s) We... We have too many different accounts that we're logged in. One second. Let me see. There we go. Let's open this one.

[4:27](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=267s) Okay, I should have prepared this better. But so ai.dev, um, so these are, you know, kind of applications that, uh, were built in AI Studio. Um, you can remix them there as well. So if you, if you scanned the slides earlier, um, you can remix these, uh, applications and also try them out yourself.

[4:52](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=292s) And so this is, you know, especially great for... You know, I'm, I'm a nightmare for baristas, so, uh, let's, let's give this a go. Hey, I would like to have a large coffee, please. No, sorry. Actually, I want a latte, uh, with soy milk. No, sorry. I want almond milk, and, uh, I want to have a lot of ice in it. Uh, no, sorry. Actually, I want it hot.

[5:17](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=317s) So what you can see is on the left-hand side, kind of verbatim, you know, we're transcribing everything that we're uttering, uh, sort of all the words, all the corrections. Uh, now, in Smart Transcription mode, what's cool is that we can actually get, you know, the transcript of what we actually meant to say. Um, and so, you know, Gemini 3.5 Transcribe with Smart Transcription, uh, is something that powers kinda a lot of, um, our sort of voice-based, uh,

[5:47](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=347s) applications. So, uh, for example, in, um, Antigravity as well, you can send a voice note. Uh, you can, you can code purely with your voice. Uh, and so using, you know, these capabilities For example, Gemini, uh, 3.5 Transcribe here, um, you can actually reason over your voice notes, uh, and extract, you know, exactly sort of what, what was meant to be said. So this is kind of the, the one side of, uh, speech.

[6:19](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=379s) So this is audio understanding, right? So if we want to enable, uh, voice capabilities for our, um, agent, we can give it kind of the gemini-api-dev skills. Uh, and so, you know, we have the Credentials API. So our managed agent, if we give it the skills, uh, and maybe a script to be able to use the Gemini API, um, so we can set up a credential, uh, with, you know, our

[6:49](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=409s) Gemini API key to allow the managed agent to actually, uh, transcribe voice notes. So, and then we can build an interface where we can send voice notes from, you know, our Telegram chat or our WhatsApp chat, uh, or what have you, uh, into our agent. Uh, our agent would understand how to use the Gemini API to then transcribe these voice notes. And so here we can very easily enable kind of voice input

[7:19](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=439s) for our application. Now, the next step, um, that's really cool is with Gemini, we can generate speech as well. And, um, we recently launched actually a, a, a speech generation model. So this is Gemini 3.8 Flash TTS, uh, and 3.8 Flash-Lite TTS. Um, it's a bit of a mouthful, but, uh, it is actually a really, really cool model. So I just wanted to show you kind of this,

[7:49](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=469s) um, sizzle reel here. I need to make a promo video for our new text-to-speech model. Let's start with a voiceover. Introducing text-to-speech. No, more like this. Introducing da-da-da-da text-to-speech. Transforms simple prompts into consistent expressive voice outputs on demand.

[8:10](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=490s) Okay. Now let's add in another voice for this dialogue scene in the script. Or choose from over a thousand ready-to-go voices. Okay. But what if we had that voice a little bit deeper? And change it however you want. Okay, perfect. Let's drop these voices into the dialogue scene. You can pick and drop your favorite saved voices. And you can direct them- Uh-huh. In a multi-speaker scene.

[8:34](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=514s) Actually, maybe it should be my voice. The lighthouse keeper watched the silver horizon as the morning fog slowly lifted across... Or recreate your own voice safely protected by a quick verbal identity check. Give your words a voice with Gemini Audio. Yeah. So this is really cool because now you can give, um, your applications a voice. Um, and, you know, Gemini TTS is really good at, uh, pronunciation. So this is an English kind of, uh, pronunciation benchmark, uh, robustness. So how good is the model at pronouncing certain difficult words? Um, there is different versions for this. Um, Gemini is really good in, uh, Mexican Spanish as well. Uh, there is one

[9:21](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=561s) for Japanese. Uh, so, uh, Gemini TTS is really good in, in Japanese, uh, as well. So if you're building kind of, you know, global applications, you can design different voices for your different audiences. And so, um, you now have credits, uh, right? So you can try this out. Uh, actually, you can try this out without credits as well. So, uh, in your personal account, you can try this out as well. And so the easiest way to try it out is in Google AI

[9:50](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=590s) Studio. Um, so now if we go to ai.studio, uh, and yeah, it's an easy domain to remember. So in the playground, um, we can see there's a bunch of different audio models. Uh, but so we can select, uh, we can go to All, and we can select our Gemini 3.8 Flash TTS. And so here we get into kind of our audio playground. And so what we can do is we can, uh, design a new voice, or we can kind of replicate, um, a voice. And so if we want to design a custom

[10:28](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=628s) voice for our application, we can simply go from the text prompt, uh, to, to a spec- a specific voice. Uh, do we have any different languages in the room? Polish. Hindi. Spanish. Okay. Uh, plenty of voices in the room, so, uh, it's great. You can try it out, um,  yourself, uh, for your different languages. Uh, Spanish is, is pretty cool. So, so what we could say is, um, uh, a really high energy, mid-twenties female from, uh, Buenos Aires with a

[11:13](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=673s) local Argentine Spanish, uh, accent, uh, hosting a morning radio show. Uh, you saw I didn't type. Uh, again, Gemini Transcribe is built into the Gemini macOS app. So if you have a Mac, uh, you probably didn't know that there is a native Gemini macOS app. Uh, and that one actually has smart transcription built in, so you can just hold the Fn key, and you can just ramble into your machine. And then what we can do is we can click Generate, um, this voice. Now, I should have specified that,

[11:52](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=712s) uh, she's hosting the morning radio show in Spanish because probably the model is now going to create that voice Speaking English, uh, which also is fun, so having kind of an Argentine Spanish accent, uh, in English. Um, so you can, you can really have some fun here. Uh, and so when you, uh, create that voice, you will get kind of three options, and we can have a listen.

[12:22](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=742s) [custom voice playback] Hey, [unclear] Well, that was, uh, neither English nor Spanish. Um, all right. So  that gives you an idea that you need to be very specific with your prompts. Let's see. [custom voice playback]

[13:01](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=781s) Yeah, generally the second option is, uh, is pretty good. Let's see. [custom voice playback] Actually, that's, that's pretty good. There's Spanish speakers, yeah.  The second one? Okay, you like the second one. That's great. So now  first one. Yeah. Um, so now you can, uh, save this voice.

[13:26](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=806s) Uh, and you get a voice ID. Um, so this voice ID is tied to the API key that was used to generate this voice. Uh, but then with this voice ID, you can use that voice to generate speech, uh, using the, the Gemini API. Uh, and so if you give your managed agent the, uh, ability to, you know-- And we have the gemini-api-dev skills. So, you know, you can, you can extend the agent

[13:55](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=835s) from, um, Philip, that, that Philip kind of set up, uh, for you with some additional skills. Uh, and I personally do like to look at my code. Um, so you can also have the Antigravity IDE, which is a separate application from Antigravity. Uh, it also gives you access to Carbon here, uh, which is great. And so you can then give it, uh, some gemini-api-dev skills here, uh, as well

[14:25](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=865s) as, you know, a script to, uh, generate to, to A, you know, use transcription, uh, with the Interactions API. Um, let me just close this here. Come on. Where, where ca- where can you close? Yeah. All right. We'll, we'll, we'll do that. That did the trick. Um, and so we can give our agent, uh, kind of skills to process kind of voice notes as well as generate voice notes using the Gemini API. Now, currently, um, the managed agents don't have native, uh, audio capabilities, uh, in the agent itself. So currently, you can give a managed agent, um,

[15:14](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=914s) text as well as images. Uh, so you would basically have to extend your managed agent here to, uh, be able to process audio files, uh, by, you know, giving it skills, giving it a script, uh, giving it access to the Gemini API, uh, to process these files and, and, um, generate kind of voice notes sort of within the managed agent sandbox. But again, the managed agent sandbox is simply a,

[15:44](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=944s) a Linux sandbox. Um, so you can give it the skills and the capabilities and the credentials to actually, uh, extend the capabilities of the agent. Okay, so now you have your voice designed. Um, you can extend your agent to, you know, you can upload a voice note into the environment of the agent. You can give it skills to process the voice note, uh, into a transcript, which you can then feed into the agent. Um, and

[16:14](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=974s) you can give it a skill to, to generate kind of voice notes for you. So... So that is kind of one, one way, you know, to, to extend your agent with these capabilities. Um, but, you know, the, the, the real sort of, uh, exciting capability is kind of the native audio, uh, real-time capabilities. And so we have a model, um, that's Gemini 3.8 Live and 3.8 Live Extended Thinking. And, uh, if you've talked

[16:54](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1014s) to Gemini in the Gemini app, uh, so that is Gemini Live, and that is, you know, based on the Gemini 3.8 Live, uh, model. And the great thing is that you can integrate this into your own applications using the Gemini Live API. Uh, so the Gemini Live API is a stateful WebSocket API, um, where you can-- in real-time, you can send text, audio, and video, um,

[17:23](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1043s) frames to the API. The, the model can reason over it in real-time, and then you can get text, um, kind of the text transcript as well as real-time audio back from the model. Now, you know, benchmarks, pretty cool here as well. Uh, I think I need to update these. There, there might be some, some new models, um, uh, in there already. But, uh, so 3.8 with extended thinking, uh, performs really well. And it's interesting as well. So if you, if you look at kind of the Arena Preference Elo, uh, so this is a benchmark where there is blind comparison, um, of voice agents, uh, being done by humans.

[18:11](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1091s) And so I, I like to say, you know, humans prefer to talk to Gemini. Um, and you know, funnily enough, they, uh, prefer to talk to a Gemini that is less smart. Um, so you can see here with, uh, the extended thinking, uh, the preference actually drops down. Um, now ultimately that comes down to kind of the, the orchestration of it, uh, because the extended thinking model, uh, is actually, uh, an orchestration of, uh, a reasoning model in the

[18:40](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1120s) background with a native audio, um, model, um, in the foreground that gives you kind of that, that native audio experience. Uh, this is also a pretty good benchmark. Um, so the, the, the cost, uh, ratio here, uh, Gemini Live, fairly affordable. Okay. So

[19:05](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1145s) looking at kind of the difference here, so with Gemini 3.8 Live, uh, and how sort of real-time models generally behaved is, you know, that you have kind of these turns where you're, you know, speaking an utterance to the model, the model reasons over it. Um, you know, if it has to do a tool call, uh, it might have to wait for that tool call to finish, and then it'll reply back with the information. Now, with Gemini 3.8 Live Extended Thinking, uh,

[19:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1176s) the model is actually orchestrated with a higher reasoning, uh, model that is running in the background. So the native audio model can actually outsource, uh, some of the reasoning to a text-based thinking model in the background. And so it stays, um, you know, conversational, uh, in-- at the same time that the, the reasoning model is, uh, reasoning in the background. And so what this means

[20:06](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1206s) is that we can kind of orchestrate, um, you know, our, our experience where we can talk to our agent, um, and we can give it function calls, uh, to actually, you know, ca-call out to our man-managed agent to, you know, perform some action on the managed agent. And as the managed agent is streaming back, um, responses or thinking tokens, we can inject that into the conversation. So while we're basically talking

[20:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1236s) to our agent, um, you know, it is doing the work in the background in the sandbox, and then it's streaming back conversations, um, snippets, you know, as like, "Oh, I'm kind of working on this now. I'm editing this file," or, you know, "These are the PRs." So it can kind of narrate that back, um, in, in real time. Again, the easiest way to try this out is, uh, in AI Studio. So you can go to

[21:04](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1264s) ai.studio/live. Uh, and so here you can select, um, your voice. Got a project in mind?

[21:25](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1285s) So currently, um, the designed voices don't yet work, uh, with the Live model. So we're working on that, um, where you can design, you know, a voice for your application, and then you can use it throughout, you know, the speech generation models. You can use it, uh, in the, the Live models as well. Um, so that is coming soon. But in the meantime, you have kind of a selection of prebuilt voices, um, that you can choose from, and

[21:55](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1315s) then, uh, you can, you know, stream in your microphone. Hey, can you hear me? Yes, I can hear you perfectly. How can I help you today? Can you see me? Yes, I can see you clearly. You're wearing a blue shirt and a light blue baseball cap.

[22:15](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1335s) What does it say on my shirt? It says Gemma on your shirt. Uh, was bedeutet das denn? Gemma ist eine Familie von leichtgewichtigen, offenen Modellen, die auf der gleichen Technologie basieren wie die Gemini-Modelle. Any Germans in the house? No? Uh, Sanskrit. Yeah.

[22:37](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1357s) Ja, ich verstehe auch Sanskrit. Wie kann ich dir heute helfen? 啊，不好意思，我不会说德文。你，你可以说中文吗？ 没问题，当然可以。抱歉，刚才用德语回复了。请问您想聊些什么或者有什么我可以帮您的吗？ 你吃饭了吗？

[22:59](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1379s) 抱歉，我们刚才不是说好用中文交流吗？您还需要我帮您做点什么吗？ Any Mandarin speakers? Yeah. Okay. We got a couple laughs there. Um, you know, I was basically asking the model, "Have you, have you eaten yet?" And it's like, "You dummy, I'm a model. I don't eat." Um, so yeah. It's funny when you understand it. But so the cool thing here is that, um, with native audio, uh, you can have this very seamless experience across many, many different languages. Uh, so

[23:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1416s) currently native audio supports, um, I think ninety-seven, uh, plus different languages. Um, but you know, there's plenty more languages that, that you can enable this. Uh, which is pretty exciting because, um, you can now, you know, make your application kind of multilingual simply through the capabilities of the model, um, because, you know, your, your tool calls, your function calls, you will only define, uh, kind of once. Um, and

[24:06](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1446s) the model knows kind of how to translate the meaning of the different languages. Um, so Enabling kind of voice for your model actually sort of allows you to, you know, internationalize your application, um, faster, which, which is pretty cool. So, um, kind of how, you know, could we build this into our application? Um, so we have a couple, um, end-to-end kinda examples

[24:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1476s) on GitHub. Uh, so this is Gemini Live API, uh, examples, um, where, uh, you can try this out. So there is, you know, different ways of doing this. We have kinda ephemeral tokens, for example, um, for you to allow to directly connect from the client side, um, which then allows you to, uh, perform kind of function calls and tool calls directly in the client application. And you

[25:06](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1506s) might have seen this experience. Uh, it actually shipped recently to Antigravity. So depending on your, um, location, uh, and your account, this might actually be integrated in Antigravity for you, which means that you can talk to Antigravity kinda in real time, um, which is, you know, sort of the, the experience you can build yourself as well with the Gemini Live API by giving it tool calls, uh, to call

[25:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1536s) out to your agent, um, to perform, you know, ac- um, actions sort of in the sandbox and then stream back, inject back responses, uh, into the conversation. And so you would basically use Gemini Live in your client application. Uh, so the client connects directly to Gemini Live, and then you give, give it tool calls, um, to, you know, perform actions, uh, for example, in the, in the sandbox, uh, to, you know,

[26:06](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1566s) kick off actions in your remote agent. So that is kinda how, how you can, uh, orchestrate this together. Now, again, you know, we recommend you use the, the gemini-api-dev skills. Uh, so we have Live API specific skills as well, uh, available. So if you install this into, you know, your Antigravity, uh, into your Claude Code, into, you know, your OpenCode, whatever your fa-favorite coding agent

[26:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1596s) is, uh, you can then very easily add these real-time conversational capabilities to your applications. Um, so I recommend installing the gemini-api-dev skills. Um, yeah, I think we'll, we'll stop here. I mean, music is pretty fun. Um, I can... Yeah, we, we, we don't have that much time, but, uh, this is, this is one of my... Let's, let's do this, uh, one demo. We'll-- we can close with that. Um, so we can generate music as well, uh, using the Gemini API. And so we, we currently have two models here, so Lyria 3 Clip as well as Lyria

[27:21](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1641s) 3.5. Um, so Clip is, uh, uh, you know, runs pretty quickly to generate short thirty-second clips. Uh, and then Lyria 3.5 can actually generate kind of full-length songs. Uh, and so this is kinda one of my favorite demos. It's the, the live jukebox, uh, DJ. Um, if you've been, you know, at some of these conferences, you've might have heard it already. But it's sort of this idea where, you know,

[27:51](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1671s) you have a real-time conversational, uh, radio DJ, right? Uh, and you give it a tool to use the Gemini API to generate a song, uh, on demand using Lyria. Uh, and so let's have a listen. So again, um, this is in AI Studio. Uh, if you, if you looked kinda in the, the apps, um, you can remix it. Uh, you can try it out for

[28:21](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1701s) yourself. Uh, so the, the QR code, uh, is this one. Uh, it's also linked in, in the slides, so if you, um, scanned the slides earlier, you can find it in there. Uh, and then we just give it microphone access. So again, on the client side, we're now connecting to Gemini Live.

[28:42](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1722s) Right then, you're live with the live jukebox DJ. Who's this speaking? And what sonic masterpiece are we gonna cook up today? Tell me, what kind of vibe are you after? And are there any specific lyrics or stories you want in there? Lay it on me, mate. Yeah. Can we get some, like, really high energy Japanese metal about all the awesome AI engineers in San Francisco?

[29:07](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1747s) Oh, yeah. Now that's what I'm talking about. Maximum energy. Absolutely mental Japanese metal about the coding wizards across the pond. Top stuff. Right then, any specific names or tech jargon- No, just surprise us. Right. Loud, mental, and full of code. Here we go. Get ready to blow your speakers.

[29:29](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1769s) So, you know, you can, you can see this here. So this, this kinda snappy real-time conversational experience, and then we can kick off an asynchronous task. So this could be literally anything. In this case, we're making an API request to Lyria. [music begins]

[29:57](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1797s) We're kinda missing the bass a little bit, I think. [timing unreliable] In the heart of the Bay City, where the dreamers ignite. We are building the future in the glow of the coding light. You know my words are wiring, connections I weave. Untangling the giants, coding the digital sleeve. Which is done.

[30:18](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1818s) Yeah, I mean, I-I-- you get the gist, right? Uh, instead of generating a song, uh, we could make a request to our managed agent, you know, to perform some coding tasks for us. So there's really a lot we can do here when we kinda put these, these models together. Um, so I hope kinda with, you know, your access to, uh, Gemini for Carbon, uh, in Antigravity, you have it for the entire rest of the day, I believe, until

[30:48](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1848s) twenty-three fifty-nine PT. Amit, is that correct? Midnight tonight? Yeah. Um, so, you know, go wild, kinda add maybe voice capabilities to your managed agent, um, you know, add music generation capabilities to, to your managed agent. Uh, there's a lot you can do. Uh, but yeah, with that, muchas gracias.  Thank you. Cheers.

[31:20](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1880s) Uh, I think we have five minutes for questions, and you can ask kinda, uh, about everything. Um, yeah. So we still have... Actually, we have a bunch of the DeepMind team here, so if everyone wanna stand up who's from DeepMind. Min, I see you there as well. You gotta, gotta stand up.

[31:43](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1903s) Um, yeah. So, you know, ask the team, um, try out Carbon, build some cool stuff. It's, it's really good. Multimodality is the one thing I want you to take away. Uh, also front-end, uh, design capabilities. Oh, yeah. Do we have a microphone? [timing unreliable] Talking pretty loud. When is Carbon gonna

[32:04](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1924s) be actually built or released? Or is it already out? This morning. Um, so it literally was released this morning. It depends on, uh, so depends on your, like, subscription. Uh, so I think if you have AI Ultra, um, it's available for you in Antigravity, or you can do pay-as-you-go through the API. Um, yeah.

[32:33](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1953s) Okay. I wanna ask that I always wanna build an app that all, uh, many people sit together in a meeting room, they talk about a feature, then AI just pick up who talks what and then build it in real-time, right? So but usually, this kind of TTS API is only for one person, right? So it'll be hard to distinguish different people, like, talk about different things. I don't know if there's a solution for that or not.

[33:00](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1980s) Yeah. No. So you, you can absolutely build that with Gemini Live and, like, your managed agents, um, for example. So Gemini Live is actually very good at understanding different people in the room. Um, and, you know, you can orchestrate it in a way where you basically collect kinda all the, you know, uh, information throughout the conversation, and then at the end, you give it a tool call to, you know, generate an implementation plan. Or,

[33:30](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2010s) you know, actually, you could theoretically have it built in real time, uh, as you're speaking as well. So yeah, it is very much possible. I think we have a demo, um, that's like a, a, a front-end. Basically, you talk to it to like, "Oh, add a, you know, input field here," and then, like, in real time, it, it just kinda does that. So something very achievable with, yeah, Gemini.

[34:00](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2040s) Please do, yeah. Uh, let us know how it goes. Cool. Any other questions? Ideas? Anyone building any, any cool things? Is fast mode more like a basic function where it's faster if it works or [unclear]

[34:22](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2062s) Uh, is fast mode-- So there is certain tiers on the API, and there is, um, what is it called? Like the flex pricing. I think, yeah, the inference tiers. Is that what you're looking for? So I think he's, he's looking to pay extra for a fast lane. Um...

[34:43](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2083s) [timing unreliable] So that the agent works faster whenever like I think that it's taking five to ten minutes. Be-best is to come to the booth because there will be, uh, Antigravity product people there. So those are the best to ask. Uh, we don't know about what they have planned. Uh, on the Gemini API, there is, like, different priority tiers which give you more reliable access or faster access. For Antigravity, we don't know.

[35:18](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2118s) Okay, one last question. You see, like, uh, you know that traditionally voice agents [unclear]. Then it became like this line of, um, this line of [unclear]. Where, like, there's various ways you can actually... Like the problem with that [unclear] data. That meant like [unclear] and having

[35:50](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2150s) a conversation. But now that these kind of models run [unclear] while they respond, like, you see this product being used for that. It, it's more like [unclear] Um, yeah. So the question-- We probably should repeat the question for-- because I think it's being recorded. Um, so the question was, you know, now we have kind of You know, originally voice agents of the cascaded pipeline, and now we have these real-time sort of full-duplex, um, models. Um, and the, the exact question is like-

[36:35](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2195s) The exact question is that like, do you see these models actually becoming-- having low enough latency to replace those cascading models? 'Cause those are pretty de-decently easy to like tune- Yeah ... latency. Um, so I think to some extent, the, the kind of real-time native audio models are still a bit of kind of future music because they are a bit of a black box, right? Um, so the, the nice thing with the cascade is that you can control every part of the pipeline individually. If there's a better, you know, transcription model coming out, you can just test that. Um, you can have your

[37:17](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2237s) benchmarks for every part of the pipeline. Um, if there is, you know, a faster reasoning model, uh, you can simply plug that in, and you can get a smarter, um, you know, voice agent. So, um, the, you know, the benefit of the cascade really is that you can measure every part of the pipeline individually. You get really, really clear observability. Um, you know, you can benchmark each piece individually. So I think if you're building kinda enterprise applications where

[37:47](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2267s) you really need that deep insight and control of each part of the pipeline, I think today you're still better off using a cascade. Now, the benefit of the, the real-time kinda native audio is sort of the, the fluidity of speech, um, the conversational flow, uh, you know, the, the real sort of being able to understand kind of local slang and sort of engage with that. You know, like if you have, you know, a Bhojpuri guy,

[38:17](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2297s) uh, you know, like being able to-- the model actually like speak back in kind of the local accent or, you know, something like that is really special. Um, but yeah, I think ultimately I see the live-- the, the native audio models, um, getting to that point where you can really, uh, control it fine-grained, you get the insight kind of, um, across the whole conversation. But I think for now, depending on your use case, um, yeah,

[38:47](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2327s) the cascade might still be better. Um, yeah. So it depends. What's the gap you think made big gap? Is it just latency or something else? Um, yeah, no, I think latency is definitely one part, but I think the other part is also just the, the tooling in terms of observability, in terms of guardrails, in terms of, you know, tool call reliability. Um, yeah, it's, it's, it's just a lot easier to, to monitor, uh, the cascade pipeline and, you know, if, if it generates a response that you don't like, you can rewrite it in real time, right? If you have kind of a magic black box,

[39:27](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2367s) that's something you can't really do. Um, yeah. So I think ultimately the, the models are getting really, really good, and we kinda need to catch up with the tooling around it, um, to, to make it really kind of robust and enterprise-ready, I'd say. Cool. Um, yeah. Thanks so much. I hope, uh, this gave you some, some more insights in terms of the capabilities that are available, uh, in Antigravity, in the Gemini API. Um, you know, multimodality, um, is what I want you to take away, flexibility and, you know, build some cool applications. Thanks so much for joining us. Cheers.
