---
title: "What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa"
description: Exa 以電池設備商搜尋與科學史問題示範如何找齊多個答案，並介紹 ATLAS 的整列評分方式
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/4P4T9fvAsmA-what-your-ai-doesnt-know-latest-trends
published: 2026-12-11
tags:
  - coding-agent
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=4P4T9fvAsmA)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與第 03 節從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-475fa4a92a0e5ba6c9ee&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

An agent can reason through a task and still miss the facts it needs to finish it. Jeffrey Pinner uses Exa’s ATLAS benchmark to show what changes when search understands a request’s constraints, reaches more sources and returns the passage that supports an answer.

![](https://i.ytimg.com/vi/4P4T9fvAsmA/hqdefault.jpg)

## Slide chapters

20 slide and demo groups · Timestamps are approximate.

![Three increasingly tall blue bars show monthly agent searches on Exa rising from 12.6 million in October 2024 to 315 million in October 2025 and 1.33 billion in October 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8cbc6a53d052435bf0448880265563490564b165695360d512c7b3b9cfbafce.webp)

Growth in monthly agent searches on Exa, 2024–2026 0:53 Agents search the web on our behalf. Exa handled 12.6 million of those searches in October 2024, 315 million in October 2025 and 1.33 billion in October 2026, roughly 100× the volume two years earlier.

![Large white text on a blue gradient asks why agents need to search at all.](https://assets.ai.engineer/sites/aiecode2025/sha256/787c7f8152350867a90c61e812462372e4bd845c8ec5186698964b7adcd52817.webp)

Why do agents need to search at all? 1:16 Frontier models can handle many tasks with what they learned in training. Search lets an agent look up what’s changed since the model’s training cutoff.

![A two-part timeline shows 2–5 months from training cutoff to model launch and another 2–3 months until the next frontier model launches. A bracket spans the combined 4–8 months.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e62dff922eab2710f73f093f546620e731d99e1a04fa992b47dc93f122f8da2.webp)

How training cutoffs leave frontier models 4–8 months out of date by replacement 1:44 Pinner puts the gap from training cutoff to launch at 2–5 months. Add another 2–3 months until the next frontier model arrives, and an agent relying on training alone could miss 4–8 months of API changes and price updates.

![Nested fields of dots compare an estimated 3,100 trillion tokens on the whole web in gray, 510 trillion on the indexed web in blue and 50 trillion in a frontier training run in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/caa517618522e9a883aad62ddeb4c65c18c226390f28850a448da6e4280751ad.webp)

Frontier training data compared with the indexed web and the whole web 2:20 Pinner estimates that a frontier training run uses 50 trillion tokens, roughly a tenth of the indexed web’s 510 trillion and 1.6% of the whole web’s 3,100 trillion. Even if the web stopped changing, models would still need to look things up.

![Three columns connect coding to APIs and changelogs, legal work to precedents and regulations, and due diligence to public statements, product reviews and market data.](https://assets.ai.engineer/sites/aiecode2025/sha256/c647f04f29be9d6fba4488a3446f0ffc94fb73ef2348f0a6714848196b4ecd71.webp)

How coding, legal work and due diligence depend on outside knowledge 3:25 An agent doing due diligence may need to check a company’s public statements against its filings, product reviews and market data. Pinner says coding and legal work also depend on accurate, complete information from multiple sources.

![ATLAS progresses from finding entities to filling columns and scoring rows. Two blue rows pass. One red row fails because a single attribute is wrong, and another fails because the entity is wrong. Every cell and the entity must be correct.](https://assets.ai.engineer/sites/aiecode2025/sha256/276e53c4c6c531427027902068021c80e306c819891dab1c96fa74a94956acb3.webp)

How the ATLAS benchmark scores entity retrieval and every attribute in a row 4:16 ATLAS gives no partial credit for a row. The agent correctly identifies Max Verstappen, his birthplace and the circuit where he first scored points. Getting his sporting country’s head of government wrong costs it the entire row.

![A line chart shows models memorizing about half of entities from before 2025 and fewer than 10% from 2026. The steepest decline occurs in the shaded period after most model cutoffs.](https://assets.ai.engineer/sites/aiecode2025/sha256/f68007fe17201e89643dabc9cb6d2196085fb321752c151ee52ea4fdbcd4e765.webp)

ATLAS model memory declines for more recent entities 4:43 On ATLAS, models recalled about half of the entities from before 2025 and fewer than 10% of those from 2026. Recall fell most sharply after the training cutoffs for most models.

![A single bar labeled Closed book shows a 9% ATLAS score using model memory alone, with no search.](https://assets.ai.engineer/sites/aiecode2025/sha256/f303c04b6fd94882a0d6c4735f177a65f816a873cc5944a86328cace3e447c80.webp)

Agents score 9% on ATLAS without web search 5:05 Agents scored about 9% on ATLAS using only what the model learned during training. That closed-book score gives Exa a baseline for measuring how much web search improves performance.

![People on Google average 3 words per query, compared with 12 words for agents on Exa. The longer example adds a specific API operation, operating mode and documentation year to a rate-limit search.](https://assets.ai.engineer/sites/aiecode2025/sha256/823313ac02ef394ba193454448fc8411325d4b12da0a97e3f116c483ec378b9c.webp)

Mean search length for people on Google and agents on Exa 5:33 People on Google average 3 words per query. Agents on Exa average 12 words. The extra words narrow “stripe rate limits” to Stripe’s API limits for PaymentIntents in live mode and specify the 2026 docs.

![A query seeks companies outside the US founded after 2018 that build machines to dismantle used electric car batteries. Three results discuss battery disposal, recycling and swapping, including a US-specific result that conflicts with the location requirement.](https://assets.ai.engineer/sites/aiecode2025/sha256/952942c9c6e08e9322744fc3edf6b683ecc15ef6d6e9882c8e103feaee6966df.webp)

Keyword search misses constraints in an EV battery equipment query 6:04 A real Exa query asks for companies outside the US, founded after 2018, that build machines to dismantle used EV batteries. None of the three keyword results names a qualifying company. The third even asks about battery swapping in the US.

![Four side-by-side cards show reported news, financial data, people profiles and scientific research. A lock covers each blurred example to illustrate restricted access.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e46835bc73233ba5df4a83e8c39479419cb0e148fef7b27893d9a5c0c432628.webp)

Paywalls restrict access to high-value knowledge 6:43 Pinner puts the same lock on a news story, an income statement, a professional profile and a research paper. Search engines that only crawl the open web never see the facts behind those paywalls.

![A 6,000-token results page plus five raw HTML pages of 16,000 tokens each yields 86,000 tokens per search. Multiplying by ten searches gives 860,000 tokens per task.](https://assets.ai.engineer/sites/aiecode2025/sha256/a2520be1aff9bd05bf82f343a30457754a4e59d7d552f53b4a083a681b93dc4a.webp)

Reading raw HTML across ten searches costs 860,000 tokens per task 7:10 In Pinner’s example, a 6,000-token results page plus five pages of raw HTML at 16,000 tokens each adds up to 86,000 tokens per search. Across ten searches, the agent reads about 860,000 tokens to extract a handful of facts.

![Large white text on a blue gradient asks how to give agents the knowledge they need.](https://assets.ai.engineer/sites/aiecode2025/sha256/433127fd22baee401865d74bce1cb30a136a055bc1199347fa83b358876f5756.webp)

How can agents get the knowledge they need? 7:54 Adding keyword search raised the ATLAS benchmark score to about 28%, but most rows still had missing or incorrect values. Pinner asks how search can give agents answers that satisfy every condition in a query.

![A query asks for companies outside the US founded after 2018 that build EV battery dismantling machines. Keyword search returns general articles, while Exa lists Hydrovolt in Norway, founded in 2020, and R3 Robotics in Luxembourg, founded in 2021.](https://assets.ai.engineer/sites/aiecode2025/sha256/f4895cf08ea4fead15e0cc57cb98e7d673b1acad1bca7226d2842ededdf1097f.webp)

Exa versus keyword search for EV battery dismantling companies 8:04 Keyword search turns up a question about US battery swapping. Exa matches “take apart” to “dismantling” and finds two companies outside the US founded after 2018, Norway’s Hydrovolt (2020) and Luxembourg’s R3 Robotics (2021).

![The upper flow crawls, filters, deduplicates and embeds pages before routing them into a vector index. The lower flow embeds each query in the same space, retrieves nearby pages by meaning and reranks them. Returned pages guide subsequent crawling.](https://assets.ai.engineer/sites/aiecode2025/sha256/9485c1b05ba1f284db1703775de0776b3e28bc55ab4a97eca1a09e2ca02c53de.webp)

Exa’s shared vector index for web pages and search queries 8:26 Exa maps pages and queries into the same space, where proximity reflects meaning. It reranks the nearest matches and uses the results to guide recrawling. Pinner reports up to a million pages a second and about three minutes from crawl to index.

![Three columns feed one search call. The public web covers over 130 billion pages. Exa Library includes over 1 billion people, 50 million companies and 100 million papers, plus legal filings. Exa Connect supplies proprietary partner data.](https://assets.ai.engineer/sites/aiecode2025/sha256/3958d57b87249fc1f954fc67d44faef64789a46059390dcb3b827d7e3013e478.webp)

How Exa combines the public web, Exa Library and Exa Connect in one search call 9:04 An agent researching a company can make one search call without knowing whether the answer is in a news story, Exa Library’s records on 50M+ companies, or proprietary data from Crunchbase via Exa Connect.

![A sentence about the 2019 Nobel Prize in Chemistry for lithium-ion batteries is highlighted within a long article and repeated in a separate answer box. The slide reports 16× fewer tokens with the same accuracy.](https://assets.ai.engineer/sites/aiecode2025/sha256/a591c71dfe0e08eb7951c5c3c955cbe244786e0a5f6f73195c7138ad7fa5b516.webp)

Exa’s sourced answer extraction and 16× token reduction 9:36 Exa extracts the one sentence in a long article on lithium-ion batteries that names all three winners of the 2019 Nobel Prize in Chemistry. The agent can cite that sentence directly. Exa reports 16× fewer tokens at the same accuracy.

![A sentence about the 2019 Nobel Prize in Chemistry for lithium-ion batteries is highlighted within a long article and reproduced in a separate answer box. The slide reports 16× fewer tokens at the same accuracy.](https://assets.ai.engineer/sites/aiecode2025/sha256/0aa66c05131d0a4473134f036b98aeaa68f7d3f17c6cc83f3b44c9baa66b4fbb.webp)

Extracting sourced answers uses 16× fewer tokens at the same accuracy 9:46 One sentence in the Wikipedia article on lithium-ion batteries names all three winners of the 2019 Nobel Prize in Chemistry. Pinner reports that giving agents just the relevant excerpt to cite uses 16× fewer tokens at the same accuracy.

![Three ascending bars show ATLAS scores of 9% for closed book, 28% for keyword search and 45% for semantic search. Separate callouts report a 56% score improvement over keyword search and 28% lower cost.](https://assets.ai.engineer/sites/aiecode2025/sha256/811f86d0128d8bd86e187ff0bfdb19526411516eede22e3c891a71dc0bd2328a.webp)

ATLAS scores for closed-book, keyword and semantic search 10:31 Pinner’s chart shows the same model scoring 9% on ATLAS without search, 28% with keyword search and 45% with semantic search. He credits the roughly 28% lower cost to extracting relevant passages so the model processes fewer tokens.

![A plus sign connects a model settings panel with Thinking and Extended effort selected to an Exa search app with an Add button. The captions explain that training fixes reasoning capabilities and semantic search provides access to better knowledge.](https://assets.ai.engineer/sites/aiecode2025/sha256/4c15efba81d75816ac8ae1753a8e4a3c7c26b955892be32fc3557fd686560e29.webp)

Extending agent knowledge with Exa semantic search 11:23 Pinner treats a trained model’s reasoning abilities as relatively fixed. Even with Thinking and Extended effort selected, an agent can improve by adding Exa to search the web by meaning.

At a glance

### Ideas worth remembering

- A model can lack a fact because it appeared after training or because training never covered it. A fresher model addresses only the first failure mode. Retrieval can supply evidence for both.
- When a research task requires complete records, score whole rows and measure how much of the qualifying set the agent found. ATLAS Row F1 penalizes both a missing company and a returned company with one incorrect required attribute.
- Check each search result against the conditions a candidate must meet. A search for companies outside the US that build machines to dismantle batteries turned up a Reddit thread about battery swapping in the US.
- Pass the original question to the excerpt selector as well as the page retriever. A passage about lithium-ion batteries can match the topic while omitting the names needed to answer who won the Nobel Prize.
- Hold the agent harness fixed and vary the evidence it receives to test whether retrieval limits performance. In Exa’s published ATLAS experiment, hiding the top seven of ten results on every search cost the same agent roughly half its original score.

01 [0:12 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=12s)

### What changes between training and the next API call

![A two-part timeline shows 2–5 months from training cutoff to model launch and another 2–3 months until the next frontier model launches. A bracket spans the combined 4–8 months.](https://ai.engineer/api/talk-essay-media/7e62dff922eab2710f73f093f546620e731d99e1a04fa992b47dc93f122f8da2)

Pinner puts the gap from training cutoff to launch at 2–5 months. Add another 2–3 months until the next frontier model arrives, and an agent relying on training alone could miss 4–8 months of API changes and price updates.

An agent can know how to use a library and still get an API call wrong because the interface changed after training. Now put that agent in charge of looking up its own documentation. What does it need from a search engine?

Jeffrey Pinner, Exa’s CTO at the time of the talk, had watched that question become a significant part of the company’s business. He reported that Exa went from about 12.5 million requests a month to just over 1.3 billion in the October preceding the talk, roughly a hundredfold increase over two years. Agents were doing the searching on their users’ behalf. [0:26](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=26s)

A model’s **parametric knowledge** is what it learned during training and can recall from its weights. Pinner estimated that two to five months could pass between a frontier model’s training cutoff and launch. Add the wait for its successor, and the knowledge available from the latest model could be four to eight months old. During that interval, prices change, courts issue rulings and new libraries ship.

Even a model trained yesterday would have a coverage problem. For a sense of scale, Pinner put the training corpus of a large model at around 50 trillion tokens, the indexed web at about 510 trillion and the wider web, including material behind logins and inside apps, at about 3,100 trillion. Those estimates compare volumes of text. They can’t tell you whether the model remembers the particular fact you need.

That distinction gets expensive in due diligence or legal research. An agent might know enough to identify a company or a ruling, yet still need several sources to establish that it meets every condition in the request. How do you measure whether the agent finished the job?

02 [3:31 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=211s)

### ATLAS gives credit for a complete row

![ATLAS progresses from finding entities to filling columns and scoring rows. Two blue rows pass. One red row fails because a single attribute is wrong, and another fails because the entity is wrong. Every cell and the entity must be correct.](https://ai.engineer/api/talk-essay-media/276e53c4c6c531427027902068021c80e306c819891dab1c96fa74a94956acb3)

ATLAS gives no partial credit for a row. The agent correctly identifies Max Verstappen, his birthplace and the circuit where he first scored points. Getting his sporting country’s head of government wrong costs it the entire row.

Exa’s [ATLAS benchmark](https://exa.ai/blog/atlas-benchmark) asks an agent to build a table. First, find every entity that satisfies a set of conditions. Then fill in the requested attributes for each one. Exa’s October 8, 2026 benchmark write-up describes 547 tasks drawn from anonymized search demand, each requiring two to ten attributes per entity. [3:31](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=211s)

Finding the names is often the easier part. From its answer-key construction logs, Exa estimated that discovering the entities took a median of four distinct web domains per task. Finding the entities and filling in their attributes took a median of 18. To build the key, two agents independently researched the values and saved a citation and a verbatim passage for each. Further checks resolved disagreements. An unresolved cell could be excluded from grading, while a verified absence of information earned credit only if the agent left the cell blank.

The headline metric, **Row F1**, makes a single wrong value consequential. A row counts only if every graded cell is correct. Precision asks what share of the rows the agent returned were completely right. Recall asks what share of the answer key’s rows it returned completely right. ATLAS takes the harmonic mean of the two for each task, then averages across tasks. Returning a few impeccably researched companies still costs points if the agent missed most of the qualifying companies.

What happens if the agent has to fill in the table from memory? One way to see the effect is to group rows by when their contents first became publicly knowable. In Exa’s [recency analysis](https://exa.ai/blog/atlas-benchmark), the question for each row was whether at least one of three closed-book models could recover it. Even older, obscure rows proved difficult. Recall fell sharply for facts that appeared after training. [4:44](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=284s)

Pinner reported an ATLAS score of about **9%** for agents running without web search. That’s the closed-book baseline for his comparison. The benchmark write-up also reports a 9% memorization figure, which counts whole tasks whose entire answer set at least one of three models recalled. That separate measure answers a different question from Row F1.

03 [5:26 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=326s)

### The search asked for companies. Result three was a Reddit thread.

![A query seeks companies outside the US founded after 2018 that build machines to dismantle used electric car batteries. Three results discuss battery disposal, recycling and swapping, including a US-specific result that conflicts with the location requirement.](https://ai.engineer/api/talk-essay-media/952942c9c6e08e9322744fc3edf6b683ecc15ef6d6e9882c8e103feaee6966df)

Pinner’s next question was [“Why don't they just Google it?”](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=326s) He contrasted a typical human search of about three words on Google with a mean of about 12 words on Exa. In the Exa traffic he described, 10% of queries ran to at least 17 words. Much of the extra language specifies dates, places, versions and other conditions that determine whether a result qualifies.

One request asked for companies founded after 2018, outside the US, that build machines to take apart used electric car batteries. The [third keyword result](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=367s) was a Reddit discussion titled “Can EV battery swapping take off in the U.S.?”

Swapping a battery is a different job from dismantling one. And a discussion about the US matches the very term the user wanted to exclude. Try filling in just the first cell of the requested table. Which company makes the machine?

Two more problems remain even if the ranking gets the geography right.

- **Access.** Reporting, financial records, people data and research can sit behind paywalls. An open-web crawler can’t rank a document it never got to read.

- **Reading cost.** Ten searches at five pages apiece give the agent 50 pages to process. At roughly 16,000 tokens of raw HTML per page in Pinner’s example, the agent can spend hundreds of thousands of input tokens just looking for the relevant passages.

Adding keyword search gave the agents access to newer facts and raised Pinner’s reported ATLAS score from about 9% to **28%**. Most rows still had missing or incorrect values. [7:33](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=453s)

04 [8:00 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=480s)

### How Exa matches a full sentence against the web

Back to the company search. Hold the request fixed and change how the engine retrieves pages. Do the candidates now satisfy the location requirement along with the other conditions? Pinner presented Exa’s semantic results as matches for the full request, including the exclusion that the keyword ranking missed. [8:00](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=480s)

The engine does much of the work before the agent asks anything. As Exa crawls pages, it extracts their meaning, represents that information as vectors and stores the vectors in an index. When the sentence arrives, Exa embeds it in the same vector space and looks up the nearest page vectors. The word *outside* can now influence the representation of the whole request. A nearby vector still represents a candidate whose eligibility the agent needs to establish.

Pinner reported that Exa could process up to a million pages per second, with about three minutes between crawling a page and getting it into the index. Those figures describe different properties of the system. The first measures how much material the pipeline can handle. The second measures how soon a page can become searchable once the crawler has reached it.

A better match against public pages still can’t recover a fact available only from a private source. Exa supplements its public web index with proprietary data from partners and information it extracts into a knowledge graph. A single API lets the agent ask for the information without first deciding which source is likely to hold it. [9:05](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=545s)

05 [9:38 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=578s)

### The query matters twice

Suppose the agent asks who won the Nobel Prize for lithium-ion batteries. A search result pointing to the relevant Wikipedia page tells the agent where to start reading. How much of that page does it actually need to support the answer? [9:43](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=583s)

The page runs to thousands of characters. Pinner put the passage needed for the citation at about **500 characters**. In this example, he estimated that processing the material directly from Google used about 16 times as many tokens as processing the extracted evidence.

The useful passage has to connect the recipients to the prize and the work on lithium-ion batteries. A short passage about how the batteries work could be an excellent match for the topic and useless for answering *who*. That’s why the original question has two jobs. It helps choose the page, then helps choose which part of that page the agent should read and cite.

### Where does the question enter the search process?

**Indexed web pages** Exa embeds crawled content and stores the page vectors.

**Agent’s question** Who won the Nobel Prize for lithium-ion batteries?

**Page retrieval** Find page vectors nearest to the embedded request.

**Passage selection** Find the text that connects the prize recipients to the work in question.

**Evidence for the agent** About 500 characters from the Wikipedia page in this example.

The page index and the query meet at retrieval. Passage selection needs the original question again because the same page can answer several different questions.

Read the diagram as text
- **Indexed web pages.** Exa embeds crawled content and stores the page vectors.
- **Agent’s question.** Who won the Nobel Prize for lithium-ion batteries?
- **Page retrieval.** Find page vectors nearest to the embedded request.
- **Passage selection.** Find the text that connects the prize recipients to the work in question.
- **Evidence for the agent.** About 500 characters from the Wikipedia page in this example.
- Indexed web pages → Page retrieval: Supplies searchable page vectors.
- Agent’s question → Page retrieval: Supplies the query vector.
- Page retrieval → Passage selection: Provides the matching page.
- Agent’s question → Passage selection: Specifies which fact to extract.
- Passage selection → Evidence for the agent: Returns the passage for citation.

06 [10:31 ↗](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=631s)

### What changed the ATLAS score

How much did the changes buy on a task that requires complete answers? In Pinner’s ATLAS comparison, the reported score went from about **9% closed-book** to **28% with keyword search** and **56% with semantic retrieval, extended sources and answer extraction**. The last configuration doubled the keyword-search score. [10:31](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=631s)

That final comparison changes several things together, so it can’t tell you how much of the gain came from embeddings, additional sources or passage selection alone. Pinner also attributed lower costs to the shorter extracts. He didn’t specify the cost baseline or unit for that comparison, so it’s hard to translate the saving into a cost per completed research task.

Exa’s [published benchmark experiments](https://exa.ai/blog/atlas-benchmark) offer a useful way to isolate search quality. In one test, the researchers kept the same agent in the [Scout harness](https://github.com/exa-labs/benchmarks/blob/master/harness/scout.py) and hid the top seven of every ten Exa results on each search. With only results eight through ten available, the agent lost roughly half its original ATLAS score. A change to the evidence reaching the model was enough to make that difference.

That’s the engineering opportunity in Pinner’s closing point. With the reasoning model fixed, you can still change the harness, the software that gives the model tools and feeds their results back to it. When a company row fails, trace the missing fact. Did the search admit an ineligible company? Could the index reach the source? Did the excerpt actually contain the evidence? Each failure calls for a different change to the system around the model. [11:11](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=671s)

### Resources

#### From the talk

- [ATLAS: Evaluating Agents on Search-Intensive Tasks](https://exa.ai/blog/atlas-benchmark) Reference [3:31](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=211s) 2026-10-08
	Exa’s benchmark design, answer-key construction and grading rules, including the distinction between whole-task memorization, row recall and Row F1. The experiments also show what happens when top-ranked search results are withheld.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=12s) All right. Hello, everyone. My name is Jeff Pinner. I'm the CTO of Exa. Thank you guys for having us here, and we're gonna talk a little bit today about things your agent doesn't know. So web search has been around now for about thirty years, long enough where at this point we're kind of used to it, and we don't really question the status quo or how it could be different with agents. Over the last eighteen months or so, Search has picked up agents as sort of a new customer. They're searching on our behalf. And so at Exa, we specifically build web search as a knowledge layer for agents. We've gone from about twelve and a half million requests a month two

[0:56](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=56s) years ago to a little over one point three billion this past October, so about a hundred X over two years. And it's not unique to Exa. If you talk-- OpenAI just announced that ChatGPT handles about a fifth of Google Search volumes, and agents in general make up just around half the volume of web traffic now. And so I think the natural question is: Why do agents need search at all? So let's start with trying to answer this before we talk about how we do search for agents.

[1:28](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=88s) So frontier models can do a lot of tasks from parametric knowledge. But unfortunately for real-world, real-world tasks, that simply isn't enough. Generally, frontier models, no matter how capable they are, are always out of date. Model launches take two to five months from training cutoff to launch. Then there's generally a few months after that before the next frontier model is released. And so taking that together, you're about four to eight months out of date

[1:58](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=118s) with whatever the latest knowledge base is. And in the meantime, the world doesn't stop changing just 'cause a model has moved from training to inference. Libraries launch, APIs change, prices change, new regulations appear, court rulings happen, um, the world continues to go.

[2:21](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=141s) And even if that weren't true, training data itself is actually just a small amount of knowledge that the model is trained on. The biggest models out there are trained on around fifty trillion tokens. The web itself is around thirty-one hundred trillion, and that includes the deep web behind things like login and apps. If you focus it down to just the web that is indexed, the thing that search engines can see, that's still about five hundred and ten trillion tokens, which means even if

[2:51](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=171s) the world didn't continue to evolve after the model cutoff happened, you would still only be indexing a very small amount of the knowledge that's out there that modu-- that models have to go and find. And for the type of tasks we want models to do, we want agents to do, there is valuable work that happens that is based on outside knowledge, whether it's across coding, legal work, due diligence work. Generally, all these tasks require correct, complete knowledge across multiple sources. And so this is what we're trying to-- the gap we're trying to close.

[3:31](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=211s) Now, the first thing to do when we're trying to close any gap is to try to measure it. And so the first thing we do is create a benchmark called ATLAS, which tries to test how well harnesses can leverage real-world knowledge. So we created the ATLAS benchmark to try to test agents in these tasks. First, we require agents to find entities that match a condition.

[4:01](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=241s) Then we require agents to enrich the knowledge with as much information as they can find. And finally, we score them against the golden answer key. And we only count rows as correct that correctly identify all aspects of what we're looking for. And so to succeed at ATLAS, you need to be consistently right and not just have a decent hit rate for individual searches.

[4:31](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=271s) So we're gonna use this as a benchmark for how we measure agent performance when it comes to knowledge retrieval. And the first thing that we find is that model memory falls off with recency. When we test agents on ATLAS, we see that model success rates fall off sharply as soon as they enter-- as soon as they encounter data that's not covered in the training set. The newer the fact is, the less the models know, and models require, or I should say, agents require data to try to achieve these tasks. And so the first thing that we can see is that memory alone, parametric memory, isn't sufficient.

[5:12](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=312s) So when we run agents with just parametric memory without web search, they score around nine percent on ATLAS, and so we use this to try to understand quantitatively how web search improves performance. So the next natural question is: Why don't they just Google it?

[5:32](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=332s) And the first reason is agents don't search like people. Generally, people type about three words into Google, uh, and that's up from about two words six years ago. Agents, on the other hand, search with more or less full sentences. The mean search on Exa is about twelve words. Uh, ten percent of queries on Exa are seventeen words or higher, and these words add constraints, versioning information, dates, places, all different types of conditions on the, on the search that keyword ranking wasn't really

[6:02](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=362s) designed to handle. And so we'll take a look at an example of that. So this is an actual query from Exa. It's a request for companies. It's a full sentence. It adds a bunch of constraints. And when you feed this into a keyword retrieval algorithm, what you really get is a handful of results that don't really answer what the query asked for. Uh, the search didn't understand the query, the result-- The third one is specifically in the US, and the result asked for data outside the US.

[6:34](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=394s) And so we're gonna come back to this in a few minutes because the second thing I wanna focus on is the fact that for a lot of knowledge on the web, Search just doesn't have access to it. Most of the valuable information isn't on the open web. Reported news, people data, financial data, research, they're all paywalled off. And so search engines that crawl the open internet don't ever see these page, pages.

[6:58](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=418s) And then lastly, even when knowledge is on the open web and your agents can access it, there's a third problem, which is efficiency. You know, if an agent makes ten searches, reads five pages from that search, gets about sixteen K of raw HTML from each page, that's about eight hundred and sixty thousand tokens just in processing results. And if you remember from the first slide, we serve about one point three billion requests a month. So that's a lot of tokens that are just

[7:28](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=448s) churning to extract information. And then finally, when you add keyword search and we look at what happens to our ATLAS benchmark, the score definitely improves. It's added recent knowledge, but we've gone up to about twenty-eight percent because most of the rows still come back with incomplete data or just wrong values.

[7:50](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=470s) And so the challenge when we look at search is how do we actually provide the knowledge to agents that they actually require? So the first thing, I told you we'd come back to this query, is at least at Exa, the first thing we do to try to tackle this task is to extract meaning out of information as opposed to just syntactical matches or keyword matches. And so we look through pages, we understand the intent of queries, and here we give you results that specifically answer the intent with all of the conditionals attached. And so in order to do this, we do what you would for a

[8:30](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=510s) modern web crawler. We crawl the internet, we do a semantic extraction, we embed it in a vector space, we index it. When your query comes in, we embed the query in the same vector space, and we find the nearest matches. And this lets us move from syntactical understanding and keyword matching to a semantic understanding of the query and the web. And we do this at a volume of up to a million pages a second, uh, with a latency of about three minutes from crawl-to-index.

[9:05](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=545s) Now, for the second problem, we need to extend it just beyond the open web. And so here we have to extend what's on the public web with both proprietary data that's partnered and knowledge graph data that we extract and represent. And this way, the agent can retrieve questions and answers that it needs to its questions without having to know where to look for them, doing this behind a single API.

[9:38](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=578s) And for the last challenge, in order to support the volume of queries that agents make, we can't simply point them to web pages. We have to extract the answers from the page and create a token-dense representation for agents to process. It's not sufficient to say, "The answer to this query lives on this webpage." You could take, for example, this question of who won the Nobel Prize for lithium-ion batteries. If you just point to the Wikipedia page, you'll get thousands of characters. The actual excerpt that matters for citation and grounding is about five

[10:13](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=613s) hundred. So there's about sixteen X more tokens when you have to process data directly from Google than when you can extract that data, and those extractions have to be semantically rich. You have to pick a segment of the text that answers the question, and so the query matters. And so what does this actually get us? When we measure with ATLAS, again, to ground ourselves, we've seen that we've improved from about nine percent on our closed-book test to about fifty-six percent when we do a semantic extraction over the internet and extended knowledge. So not only do we get about five X higher of a score,  excuse me, but we also reduce the cost by about twenty-eight percent due to the token efficiency of the extraction. And so we

[11:02](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=662s) start to demonstrate quantitatively that improving access to knowledge actually improves performance of the underlying agent. And so, uh, yeah, in general, I think the main takeaway that we've hopefully expressed is that while reasoning capabilities on our frontier models are relatively fixed, a lot of improvement can be done in agentic performance by extending the harness and giving it access to semantic meaning across the internet. That's it. Thank you.
