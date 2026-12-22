---
title: "Pydantic is all you need"
description: Jason Liu 說明 Pydantic 模型、function calling、Instructor 與明確驗證如何把模型輸出變成軟體可檢查的型別物件
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/yj-wSRJwrrc-structured-llm-outputs-with-pydantic
published: 2023-11-02
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=yj-wSRJwrrc)，上架日以台灣時間計。場次：AI Engineer Summit 2023（2023-10-08 至 2023-10-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/5a/5ac6d673a07f763b2d463c038bf4b394c45c6fa8cf1af02de23c253424f4fe70.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/yj-wSRJwrrc/hqdefault.jpg)

## Slide chapters

55 slide and demo groups · Timestamps are approximate.

![A stage view with the title slide, “Pydantic is all you need.”](https://assets.ai.engineer/sites/aiecode2025/sha256/08700bd178d32eb90cf86745f4f0cf330c177f6d9a09cec5e266ede6c3c7d921.webp)

Pydantic is all you need 0:14 The talk introduces structured prompting: using objects to define what a language model should return.

![Black slide stating that large language models are eating software.](https://assets.ai.engineer/sites/aiecode2025/sha256/a07c19db503b0438b762272278d9430098b32a1703c706b4abfa37a81bd04975.webp)

Large language models are eating software 0:40 The speaker frames language models as eating software and introduces structured prompting: using objects to define what a model should return.

![Slide states that 90% of applications output JSON or need structured output parsed with regex.](https://assets.ai.engineer/sites/aiecode2025/sha256/a16cc518e4c10b4e621028033ef62359362a1da45bad059e9cdb12c80c2ef01c.webp)

Applications and structured output 0:47 The speaker estimates that 90% of applications built ask language models for JSON or other structured output, and calls the experience of parsing it with regex terrible.

![Slide states that LLMs need to be backwards compatible with existing software.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f8adf093012fe7dac2f58b5ad4f538f80afbc42db5905ca366e7e96a0a17d39.webp)

Compatibility with existing software 1:00 Many existing systems cannot be changed, so language models need to work with software already in place.

![Slide about processing input data and integrating with existing systems through APIs and schemas.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b7929579b256162941b1638959c39eda759b5fcdfc2e6b160a08211544e6e19.webp)

Building systems, not chatbots 1:12 Language model applications process input data and integrate with existing systems through APIs and schemas, which developers may not control.

![Slide about processing input data and integrating with existing systems through APIs and schemas.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc3b9cf969b10fd6cbf058ee98f150b835101e4f53f9f6c66e7d4057a95a8334.webp)

Building systems, not chatbots 1:19 Language models need to process input data and connect to existing systems through APIs or schemas developers may not control.

![Slide about processing input data and integrating with existing systems through APIs and schemas.](https://assets.ai.engineer/sites/aiecode2025/sha256/5a22985939a7791638e728cba7576bc1b3fe2d83e42aac0e6cf64dff60dacc7b.webp)

Building systems, not chatbots 1:21 Language model applications need to process input data and integrate with existing systems through APIs or schemas that developers may not control.

![Agenda covering function calling, Pydantic, Instructor, Marvin, validation, design patterns, and applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f534d4e55942daaeba9e60e428042e6a8085866b39a95e7d3125b1c23dd1d01.webp)

Goals for today 1:26 The talk introduces function calling and Pydantic, then uses Instructor and Marvin to make prompting easier. It also covers validation, design patterns, and applications.

![Full-screen agenda covering function calling, Pydantic, Instructor, Marvin, validation, design patterns, and applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/d34be165829db346169afd326eb3ffc6a9a8e80e3d084a78e79b60f95cd2e61a.webp)

Goals for today 1:29 The talk introduces function calling and Pydantic, then covers Instructor and Marvin for easier Pydantic-based prompting, validation, cleaner code, design patterns, and applications.

![A JSON response example shows inconsistent keys for two requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/30245ff549a735aed98dd36bc676c1665849b6125320e78713612f4e3ed503e4.webp)

Please please return JSON 2:02 A mock response wraps JSON in conversational text and uses user for one request and username for another, making the output harder to consume reliably.

![A function signature maps a prompt string and schema string to a string, likening the workflow to writing code in TextEdit instead of an IDE.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae564b87a6ab8f15eef66f666720732cb0f66aa163ef5ccd9152f241241f69c7.webp)

Prompts, schemas and outputs as strings 2:37 When prompts, schemas and outputs are all strings, the speaker compares the workflow to writing code in TextEdit without an IDE’s linting, type checking or syntax highlighting.

![A slide says OpenAI function calling solves the problem, with the qualification almost.](https://assets.ai.engineer/sites/aiecode2025/sha256/9385ac485ef60dbfbc03cc1ea72d5a5fd9fadfb3ce16d50438d0eff13ddea6bd.webp)

OpenAI function calling solves this—almost 2:48 Function calling lets developers define an output JSON Schema and makes the JSON easier to parse, though the speaker cautions that its contents still need checking.

![A three-step weather API workflow appears beside a user-extraction function schema with name and age fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/1878ede7792189f7d10e898ffed1b49f902a630932f9af4d958a8253c9a5614a.webp)

Function calling example 2:55 The weather example sends a model response to an API, then returns the result to the model for a summary. Alongside it, an ExtractUser schema specifies required name and age fields.

![The slide identifies missing keys, missing values and hallucinations as risks when working with dictionaries.](https://assets.ai.engineer/sites/aiecode2025/sha256/66b73f938ca5c58f4ee1d96a049cfc827f99191719f5c5ac8215b0dd72bc245b.webp)

Complex structures and unsafe dictionaries 3:23 After json.loads, dictionaries may have missing or misspelled keys, missing values, or hallucinated content, making complex structures feel unsafe to work with.

![Python code checks dictionary keys and converts age and activity values.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea28c71c437779933c0919d4b51fca9f33a63013f494bffdd399cb1405df55fb.webp)

Manual data validation 3:43 All four dictionary lookups default to None. Only age and is\_active get extra type checks. The code tries to convert age to an integer and parses an activity string by comparing its lowercase value with 'true'.

![Pydantic overview lists type hints, validation, monthly downloads and JSON Schema output.](https://assets.ai.engineer/sites/aiecode2025/sha256/3631ba4de9d565d2bed56f716b6249cf2291560cf4e8df5795f0863f51a377f6.webp)

Pydantic overview 3:53 Pydantic uses type hints to validate fields and models, and outputs JSON Schema for communication with OpenAI function calling.

![Python example defining a Delivery model and parsing a timestamp and dimensions.](https://assets.ai.engineer/sites/aiecode2025/sha256/38abc1d7ff347036c9a4b2846794cd2d1bbd01ede6cd7eb6adfba03ae5bae21f.webp)

Pydantic Example 4:39 Pydantic parses a timestamp string into a datetime and a list of numeric strings into an integer tuple. The typed fields also give IDEs autocomplete and spell checking.

![Introduction to structured prompting using Pydantic and function calling.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0e737558faeedb9d03cfb0ccf5041cac715ebab48581c02b510ba4cdafc55d9.webp)

Introduction to structured prompting 4:44 Structured prompting uses Pydantic and function calling to express prompts as code that can be inspected and reviewed.

![A function signature maps a prompt string and model schema to a model.](https://assets.ai.engineer/sites/aiecode2025/sha256/a08d1cd9e0847304922b663cec52e097fac615313035f64acf02dbdda6fcdc83.webp)

Prompt and schema to model 4:58 A prompt and model schema become inputs to a function that returns a model. The speaker frames this as familiar code to manage, rather than migrating JSON schemas in one-shot examples.

![Instructor title slide with a package installation command.](https://assets.ai.engineer/sites/aiecode2025/sha256/4b9e459a25b2b7142a81a5b151c3860a019ee6acf4821026eca611e11b3590fb.webp)

Instructor 5:14 The speaker introduces Instructor, a Python library he built to let developers specify the type of data they want back from OpenAI function calling using a Pydantic model.

![Code walkthrough importing and patching Instructor and defining a Pydantic model.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f7f830e0e76c9c41f56e4e87ec4e8d6a4a5df34d7e19b09c2271d608fde4de4.webp)

Import and define the model 5:23 Calling instructor.patch() adds a response\_model parameter to OpenAI’s completion API. Passing UserDetail there tells the API to return a Pydantic object with a string name and an integer age, giving developers type checking and autocomplete.

![Slide recommending Marvin as an AI engineering framework using Pydantic.](https://assets.ai.engineer/sites/aiecode2025/sha256/57c22f335238a1b9c811222f6bb9a0279f8ff8ecf70e406ef2d0fd2395273502.webp)

Marvin framework 5:47 The Instructor example relies on OpenAI function calling. The speaker recommends Marvin for developers who want to use Pydantic with a wider range of language models and capabilities.

![Slide reading “This goes beyond JSON.”](https://assets.ai.engineer/sites/aiecode2025/sha256/ec3dbb99f101f56b4627ca18c6f0a5ca065b5d91d8c9b4576dc79907a75efe11.webp)

Beyond JSON 6:01 The talk shifts from generating JSON to what application code can do with the result. A Pydantic object can hold references to other objects and define methods that act on its data.

![Slide describing nested references, methods, and returning object instances.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad4b9f2c44e2c6ee91914e0e3eef9c12380979709c927e810d62f945c6068f01.webp)

Objects beyond dictionaries 6:07 Returning a model instance gives callers access to its nested objects and methods. The speaker argues that keeping behavior with the data makes code easier to maintain as objects pass between systems.

![Code defining user models with a method, an address, and nested friend references.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e8180cad07e7510ea82b1991d37d2e92f9a4325fe81b73989570c76f30fc682.webp)

Pydantic model examples 6:27 UserDetails defines a name, an age, and a hello() method. Two subclasses reuse all three. One adds an address, while the other uses UserDetails again to represent a best friend and a list of friends.

![Slide stating that docstrings and field descriptors form part of the JSON Schema sent to OpenAI.](https://assets.ai.engineer/sites/aiecode2025/sha256/d6d644d542c61cd1ff1a5d1286a8c80c4e8f7eef20a4f341e68cca7465e80536.webp)

Model represents prompt, data, and behavior 6:49 A Pydantic model does three jobs. Its fields define the data, its methods define behavior, and its docstrings and field descriptions become part of the JSON Schema sent to OpenAI, helping guide the response.

![Slide calls for good variable names, descriptions, and docstrings.](https://assets.ai.engineer/sites/aiecode2025/sha256/a75511a086cc3ea5b40d299499e1079e5dc46d4be5f28caf04c60cf2ba76e835.webp)

Code, prompt, and data quality are in sync 7:07 Reviewing the Pydantic model means reviewing the prompt and the expected data structure together. Clear variable names, field descriptions, and docstrings matter to both the developer reading the code and the language model receiving the schema.

![Code uses an LLM validator to reject an objectionable answer and shows a validation error.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b0e91c4327a3fc7b58ebaa0f56197e4ed265190e665f030b9be7f76bd70adc8.webp)

Handle ‘magic’ Validations 7:42 Instructor asks a language model to judge whether an answer is objectionable. When the answer recommends being evil and stealing, the model supplies the explanation and Pydantic raises a ValidationError the caller can catch.

![Code configures retries and appends validation errors to the messages for another attempt.](https://assets.ai.engineer/sites/aiecode2025/sha256/f67e9cc3c8fef99880e01a784d39b3f65cd4fc426a94d5d3cd750e985b13d821.webp)

Reasking for validation errors 8:15 With max\_retries set to 2, Instructor can give the model another attempt. If validation or JSON decoding fails, the handler appends the previous response and asks the model to correct the function call using the error details.

![Slide stating that validation, error handling, and re-asking are separate systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/166579a7c360eca5004a7ecf4e841753e9d7888088de0e44f44d60c8788f27e2.webp)

Nothing special, just control flow 8:32 Validation, error handling and asking again are separate steps in code. A validator can count characters or check a name against a database, while the retry logic decides when to send errors back to the model.

![Slide connecting structured prompts, structured outputs, and structured thoughts.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e85292537d7cf040aaa9b4a908c183c5c3ffc4bba5fd45a528b6edd3272ba7b.webp)

What else can we do? 8:56 The talk moves from structuring a model’s output to thinking through what it should be able to express. The next example asks how a model can report that it couldn’t find the requested information.

![Python code defines user details and a result model with optional result and error fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/b78aff59a5ef6c6b524924ad76a7a9c297149d8586e55128b972aaa9ba7db257.webp)

Optional user result model 9:01 A missing role and a missing user are different cases. UserDetail allows the role to be None. MaybeUser lets the entire result be None and carries an error flag and message, so callers don’t have to search the reply for a particular phrase.

![Code and example responses show a populated user result and an error for an unknown user.](https://assets.ai.engineer/sites/aiecode2025/sha256/da11660fa1656bb935151e1a7a57f50ad9f4af81a1a96e4aacde87449d87b335.webp)

Handling missing data 9:32 Both calls return the same three fields. Jason’s result contains his age, 25, and his role as a scientist. For an unknown user, the result is null, the error flag switches to true and the message says “User not found”.

![Python code checks an error, raises an exception, and asserts fields on a returned user.](https://assets.ai.engineer/sites/aiecode2025/sha256/618f017212f37f0d3b4799b7ee842dc45d7cee581e1d5c0c463512dadebc4fb4.webp)

Handling a user result 9:38 The caller checks the error flag first and raises a ValueError with the returned message if it’s set. Only when a result is present does the code check that the extracted name is John Doe and the age is 42.

![Python models define a time range and use it for work and leisure periods.](https://assets.ai.engineer/sites/aiecode2025/sha256/34ebb15367ebd00b7a5aac122f093269e47bccbd662caeb050e723a2088422e0.webp)

Reusable time ranges 9:47 Work and leisure each use the same TimeRange model, with integer start and end times in hours. If the model misreads those times, the speaker suggests adding a reasoning field to TimeRange so both uses share the change.

![Python model defining a TimeRange with chain-of-thought, start-time, and end-time fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f9b8ee41340423700294daa6f4bb25e8be0127075f2efb96e3bf4e410e1c0e6.webp)

Chain of Thought in a TimeRange Component 10:02 Adding a chain\_of\_thought field to TimeRange lets every use of the component ask for reasoning about the start and end hours. The speaker suggests enabling it in tests to measure the latency and performance trade-offs before deciding whether to use it in production.

![Python models defining key-value properties and a user with a list of properties.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0164edec680a7a36c91f7cec82125ce64fe336bf4ad6dff5f7bf368494db03c.webp)

Extract Arbitrary Values 10:28 UserDetail keeps age and name as fixed fields and collects other relevant details as a list of string key-value pairs. The speaker suggests using validators to catch inconsistent keys and asking the model to try again.

![Python models define user details and lists of friend IDs.](https://assets.ai.engineer/sites/aiecode2025/sha256/e43665b83c42a890cbe0a2a6ef72b0ea13e779a4d6ef815932572050a758e889.webp)

Extract Entities and Relationships 10:56 Each user gets a unique ID and a list of friends’ IDs. Matching those IDs across the UserRelationships collection turns individual profiles into a network of people and their connections.

![Structured prompting models the prompt and data and can attach behaviors through methods.](https://assets.ai.engineer/sites/aiecode2025/sha256/e7c854d0b41ae4bee5ae3fa71290aa0f771bdeeb33379858e229f14b1e74a987.webp)

Structured prompting components 11:06 A reusable model can hold the prompt instructions and the data they describe. Adding methods to the same model lets developers define what the resulting object can do.

![Slide states that structured prompting outputs data structures representing knowledge, workflows, and plans for downstream computer systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/dcc342bdf499fed55191bde79c9463b9cd2ae65923e5a87e0dae796be2ae1656.webp)

Structured prompting outputs data structures 11:49 A language model can return a graph that ordinary code can traverse or a workflow that another system can run. The speaker suggests generating the data for Airflow to execute a plan.

![Slide lists knowledge graphs, segmentation, planning, and citations as advanced applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5bd663e67fdcebd8c2ebc6bd24fe0fb0f83ec25be0fa4dec1edaa1673e5eaa2.webp)

Advanced Applications 12:07 The talk moves from designing reusable models to applying them to knowledge graphs, segmentation, planning and citations. Retrieval-augmented generation is the first example.

![Slide titled “Retrival Augmented Generation (RAG),” with retrieval misspelled.](https://assets.ai.engineer/sites/aiecode2025/sha256/08778df834b5d314a9eb95ec6802cf3d152eecaf76a2f1d6d9c5fbf0893e0208.webp)

Retrieval Augmented Generation (RAG) 12:15 The first application asks when a single vector search is enough. The speaker describes requests that need multiple search backends, query rewriting or decomposition, and time filters for recent results.

![Bullets describe splitting a request into searches; Python models define search types and asynchronous execution.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e16f73f1167ac54eeb401ab133d30cf19d78e6ea9d2299f60d780f80173d173.webp)

Search segmentation and execution 12:40 The prompt splits a request into dated queries for email or video search. Each Search object leaves the backend call for the developer to implement. MultipleSearch uses asyncio.gather to run those calls concurrently.

![Python code segments a request into video and document searches and executes them.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf1433d58536e0f8caaf858ee9e7000c331065e2a0ac7f4b18d116f0e5d85d84.webp)

Segmenting a request into searches 12:59 One request asks for last week’s investment case study video and policy documents. The model returns a MultiSearch object whose execute() method sends the first query to video search and the second to email search.

![Section slide titled RAG with Planning, with a presenter inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/1bc9d153151c30c4041aab705997aa86d2f39c2fddfee049f0dc35e6389de49a.webp)

RAG with Planning 13:22 The next example moves from splitting a request into searches to planning which questions need answers before others can run.

![Python models define queries with IDs, questions and dependencies, and a query plan containing a graph.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae1cd7c6ebc4d7b03ff821320d2ab61a69ce511a4c3cca6e286e291b8f10a15e.webp)

Query plan data model 13:34 Each Query carries an ID, a question and the IDs of queries it depends on. The field description doubles as the prompt, telling the model when to introduce a subquestion. QueryPlan collects the result into a graph.

![A query planner breaks a population comparison into four dependent questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f8d84996bc6389862a663aa680b80754a618dc885394b3b62a0cbc84e7afde6.webp)

Population comparison query plan 13:43 The planner can look up Canada’s population while identifying Jason’s home country. Only the second country’s population lookup has to wait for that identification. The final calculation needs both population figures.

![Title slide: Extracting a Knowledge Graph.](https://assets.ai.engineer/sites/aiecode2025/sha256/0fd2a81448e6d5a90a044043b0929bfc3f6bc85a69f5b7aa2dde5c8eb46ca5ba.webp)

Extracting a Knowledge Graph 14:14 The next demo turns a topic into a graph of related concepts. The speaker models the output to match Graphviz so the same data can drive the visualization.

![Slide describing a knowledge graph prompt, node and edge models, and a Graphviz rendering method.](https://assets.ai.engineer/sites/aiecode2025/sha256/4bdc49b61829bc2ef8fc02d48f2915b616699ae11d84df21ac1463c3ce0e9e73.webp)

Knowledge Graph Structure and Rendering 14:22 The Pydantic models mirror Graphviz’s inputs. Each node has an ID, label and color. Each edge names its source and target. A method on KnowledgeGraph loops over both lists and renders the diagram.

![Code example requests a detailed knowledge graph and specifies a structured response model.](https://assets.ai.engineer/sites/aiecode2025/sha256/78ad92f4e74c5c1e887e9e4817a91f61a92aec77baf7ddabcc0bf3e893a54900.webp)

Generating a Knowledge Graph 14:39 The entire user prompt asks for a detailed knowledge graph of the input. Setting response\_model to KnowledgeGraph tells the model how to structure the answer for Graphviz, keeping the field definitions out of the prompt.

![A directed graph links quantum mechanics to principles, applications, and related concepts.](https://assets.ai.engineer/sites/aiecode2025/sha256/826c9926d830b2e777da76b59ea3029a7ae2c8cc66ec93402e5129efd5109dba.webp)

Quantum Mechanics Knowledge Graph 14:44 The generated graph splits quantum mechanics into principles and applications. Follow the principles branch from superposition to entanglement, or trace wave-particle duality through quantum states to measurement. The applications branch leads to quantum computing.

![A prompt and Python validators check that answer facts contain quotes found in the source text.](https://assets.ai.engineer/sites/aiecode2025/sha256/ceac6fdb0bc940f41a673bb38531c1a31e991167d6dc59ef4a81b2c2e08e12db.webp)

Validating Source Citations 15:08 The answer is a list of facts, each paired with quotes from the source. One validator keeps only quotes that appear verbatim in the original text. A second drops any fact left without a matching quote.

![A slide says that more capable language models leave room for creativity in modeling.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a1f88c5579e3912b09cc3df1b9ae7c5f4ad6a6fbb7d22c49f851b40d01c27b1.webp)

Creativity in modeling 16:14 As language models become more capable, the speaker expects more of the work to shift toward domain modeling. Developers can give individual objects their own instructions and use recursive structures to represent complex relationships.

![A slide displays the Instructor documentation cookbook and a list of example applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/194ce33dbc1c2f58af5bcc4d4561e50457e0d82389f3330d11df3823523163c7.webp)

Instructor documentation and cookbooks 16:30 Instructor’s cookbook organizes function-calling examples by task. Readers can see how to retrieve exact citations with regular expressions, split complex questions into subqueries, or extract multiple tables from text. The docs also include a prompting guide.

![A closing slide points to documentation and an experimental interface for function calling.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad0e1679faa3224ec54641028aa1d27cbea6e464bc300f85c495c0cdb72fcf75.webp)

Closing resources 16:53 The talk closes with two places to explore Instructor. The documentation is at jxnl.github.io/instructor, and useinstructor.com showcases experiments with custom interfaces for function calling and structured evaluation.

Read the talk

## Structured LLM Outputs With Pydantic: From Fragile JSON to Programmable Systems

![Selected presentation frame from Pydantic is all you need: Jason Liu at 354 seconds](https://ai.engineer/api/talk-essay-media/487a92cb6064b8fb5be3f41d0b2aa01691cd85f6cb300ac7edd6c9845e63618c)

Structured LLM Outputs With Pydantic: From Fragile JSON to Programmable Systems

Jason Liu explains how Pydantic models, OpenAI function calling, Instructor, and explicit validation turn language-model outputs into typed objects that existing software can inspect, execute, and maintain.

From a talk by [Jason Liu](https://ai.engineer/speakers/jason-liu)

At a glance

### Ideas worth remembering

- Use **Pydantic models** to express the output contract in typed, reviewable code and generate the JSON schema needed for OpenAI function calling. [3:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=184s)
- **Instructor** could turn model responses into objects only through OpenAI function calling at the time. **Marvin** was suggested for applications that needed broader model support. [4:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=299s)
- Keep field descriptions, docstrings, validation rules, and object behavior together so the prompt and application contract evolve as one reviewable unit. [5:57](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=357s)
- Handle invalid or uncertain outputs with explicit validators, bounded retries, optional results, and structured errors instead of relying on sentinel phrases or unverified prompt compliance. [7:51](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=471s)
- Represent retrieval requests and query plans as executable data structures so conventional code can select backends, apply filters, schedule parallel work, and resolve dependencies. [11:41](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=701s)
- Ground generated answers by requiring supporting excerpts to exist in the source text, while recognizing that substring verification confirms textual presence rather than complete interpretive correctness. [14:36](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=876s)

01 [0:14 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=14s)

### The real integration problem is not chat—it is structured data

![Selected presentation frame from Pydantic is all you need: Jason Liu at 174 seconds](https://ai.engineer/api/talk-essay-media/8904825223338bad556a3279cdde814011342962455687237bb45e331d3110b9)

The real integration problem is not chat—it is structured data

Jason Liu frames the central production problem as connecting language models to software that already expects specific schemas, APIs, and data structures. Although many developers encountered these models through chat interfaces, the systems they build often need to process inputs and produce structured outputs compatible with interfaces they cannot change. In that setting, asking a model for JSON and hoping the result can be parsed is not a reliable programming model. [0:14](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=14s)

Even when an answer resembles valid JSON, subtle contract violations can remain invisible until downstream code fails: one response might use a user field while another uses username, or the model might surround its payload with conversational text. Liu argues that these errors should surface through explicit contracts rather than relying on logs, regular expressions, and careful inspection of strings. [2:07](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=127s)

**OpenAI function calling** improves the situation by allowing developers to specify an output JSON schema and receive structured arguments in a more predictable location. However, Liu emphasizes that parsing JSON into dictionaries still leaves applications exposed to missing keys, incorrect types, spelling differences, and additional handwritten checks. A better interface needs to validate the data and give application code an object it can use directly. [2:07](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=127s)

02 [3:04 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=184s)

### Make the Pydantic model the application contract

![Selected presentation frame from Pydantic is all you need: Jason Liu at 346 seconds](https://ai.engineer/api/talk-essay-media/979e47be34310d64be4cdfee02deb8d8b8be41fe9007c71a00103899075b812c)

Make the Pydantic model the application contract

Liu presents **Pydantic** as the missing layer between language-model responses and conventional Python systems. Its type hints define data models, its field and model validation enforce expectations, and its JSON schema output provides a format that can be passed into OpenAI function calling. In his delivery example, a timestamp supplied as a string and dimensions supplied as a list of strings can be parsed into the declared datetime and tuple-of-integers representations. [3:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=184s)

The benefits extend beyond successful parsing. Once timestamp and dimensions are declared fields, an IDE can expose their types, offer autocomplete, and catch naming mistakes. The prompt also becomes more reviewable: instead of burying the desired structure inside a long text instruction or manually maintained JSON example, developers express the output contract in code they can inspect and evolve. [3:58](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=238s)

Liu describes **Instructor** as a library he built to connect this contract to OpenAI function calling. In the workflow he presents, developers patch the completion API, declare a Pydantic object as the response model, and receive an instance of that model instead of manually extracting an untyped dictionary. He notes that patching the completion API is a debatable design choice and that this implementation only works with OpenAI function calling; he identifies **Marvin** as an alternative framework offering access to more language models and additional capabilities. [4:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=299s)

03 [5:57 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=357s)

### Unify prompting, validation, and recovery inside the model

![Selected presentation frame from Pydantic is all you need: Jason Liu at 491 seconds](https://ai.engineer/api/talk-essay-media/fc05b5650d31642403d4c979761d581572520abb8d0d3aa358d0340291e5ec20)

Unify prompting, validation, and recovery inside the model

A Pydantic model can represent more than a flat response: it can contain nested references, lists of related objects, reusable classes, and methods that define behavior. Liu illustrates this with user details, addresses, best friends, and collections of friends. Because class docstrings and field descriptions become part of the JSON schema sent to the model, documentation influences both how the model interprets its task and how developers understand the resulting objects. [5:57](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=357s)

This produces a single review surface for **prompt quality, data quality, and code quality**. Good variable names, descriptive fields, and accurate documentation become operational parts of the model interaction rather than separate artifacts that can drift apart. Liu’s argument is not simply that structured generation produces cleaner JSON; it is that the model should capture the prompt, the data, and the behavior together. [5:57](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=357s)

Validation adds an explicit boundary around model output. Standard validators can normalize or reject values and return errors that application code can catch, while an LLM-backed validator can assess a qualitative condition such as whether a statement is objectionable. Instructor can then use a configured retry limit to send validation failures back to the language model and request a corrected response. [6:50](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=410s)

Liu distinguishes this retry loop from broader prompting frameworks: the mechanism is **validation, error handling, and re-asking** implemented as separate, manageable pieces of software. Rules can include a maximum character count or an external check that a name exists in a database. The tradeoff is that developers must define the relevant constraints and recovery behavior explicitly, rather than assuming the initial prompt will enforce every business rule. [7:51](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=471s)

### Validation and correction loop

**Model response** Generate a candidate structured object.

**Validate** Apply model and field constraints.

**Collect errors** Capture failed validations and messages.

**Re-ask** Return errors to the model within max retries.

Validation failures become corrective feedback for another bounded generation attempt.

Read the diagram as text
- **Model response.** Generate a candidate structured object.
- **Validate.** Apply model and field constraints.
- **Collect errors.** Capture failed validations and messages.
- **Re-ask.** Return errors to the model within max retries.
- Model response → Validate: check output.
- Validate → Collect errors: on failure.
- Collect errors → Re-ask: send feedback.
- Re-ask → Model response: try again.

04 [8:47 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=527s)

### Model uncertainty and reusable structures explicitly

![Selected presentation frame from Pydantic is all you need: Jason Liu at 651 seconds](https://ai.engineer/api/talk-essay-media/f485ac048405fbbfd9e97a869efcfff3d135a2337bd29e3605760a6df20aeac3)

Model uncertainty and reusable structures explicitly

Structured outputs can express uncertainty without depending on a model to reproduce a specific sentinel phrase. Liu proposes a wrapper that contains an optional extracted user, an error, and an error message, while individual fields such as a role can also be optional. This **escape hatch** makes an absent result a first-class application state that downstream code can branch on, instead of a fragile string comparison against a phrase meaning that the model does not know. [8:47](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=527s)

Reusable components also make prompt behavior more modular. Liu defines work time and leisure time using the same time-range structure, with start and end fields shared across both. If extraction is unreliable, he suggests adding a chain-of-thought field within that component and comparing configurations with and without it to understand **latency and performance tradeoffs** between testing and production. [9:49](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=589s)

For open-ended extraction, a list of key-value properties can represent arbitrary attributes without abandoning structure. Consistent property keys can be encouraged through instructions, checked through validators, and repaired through retries; an explicit index can help constrain the list to a desired number of properties. Similarly, users with identifiers and lists of friend identifiers can represent a network that ordinary graph-processing code can traverse. [9:49](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=589s)

05 [11:41 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=701s)

### Turn retrieval, planning, and citations into executable data

![Selected presentation frame from Pydantic is all you need: Jason Liu at 932 seconds](https://ai.engineer/api/talk-essay-media/c8d9d53a46370741766194b2accf6e2f9be2446d4bebc0713a52b76afc5228f6)

Turn retrieval, planning, and citations into executable data

Liu applies the same modeling approach to **retrieval-augmented generation**. Rather than assuming every question maps to a single vector search, he describes structured search requests containing a search type, title, query, and date filter. A method can dispatch video searches and email searches to different backends, while a model-generated list of searches can be processed asynchronously using conventional application code. [11:41](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=701s)

Planning can also be represented as a graph. Liu describes a query plan whose nodes contain an identifier, a question, and dependencies, allowing independent lookups to run in parallel before later nodes combine their results. His example contrasts this single model-generated plan with repeatedly asking an agent what to do next; after the plan is produced, execution becomes an ordinary dependency-management and retrieval problem. [12:37](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=757s)

For **knowledge-graph extraction**, Liu recommends shaping the generated structure to match the graph visualization API as closely as possible. By aligning model output with the downstream consumer, the code needed to create and render a graph becomes simpler. He presents a description of quantum mechanics as an example input that can be transformed into a visualization through a compact implementation. [13:40](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=820s)

The most stringent example concerns grounded question answering. Liu models an answer as a list of facts, each associated with one or more substring excerpts from the source text. Validators discard facts whose excerpts cannot be found in the original chunk, and a second validation layer retains only facts with at least one verified excerpt. This proves that cited text exists in the supplied material; the mechanism described checks substring presence and does not, by itself, establish that every interpretation or paraphrase is correct. [14:36](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=876s)

### Dependency-aware retrieval execution

**Query plan** Generate nodes with identifiers, questions, and dependencies.

**First lookup** Run an independent retrieval.

**Second lookup** Run another independent retrieval in parallel.

**Dependent node** Wait for the required earlier result.

**Final merge** Combine the available dependency results.

One generated query plan exposes parallel lookups followed by dependency-based merging.

Read the diagram as text
- **Query plan.** Generate nodes with identifiers, questions, and dependencies.
- **First lookup.** Run an independent retrieval.
- **Second lookup.** Run another independent retrieval in parallel.
- **Dependent node.** Wait for the required earlier result.
- **Final merge.** Combine the available dependency results.
- Query plan → First lookup: independent.
- Query plan → Second lookup: independent.
- First lookup → Dependent node: required result.
- Dependent node → Final merge: dependency resolved.
- Second lookup → Final merge: combine results.

06 [10:50 ↗](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=650s)

### Treat future capabilities as domain-modeling opportunities

![Selected presentation frame from Pydantic is all you need: Jason Liu at 858 seconds](https://ai.engineer/api/talk-essay-media/54b3768aabc50b5e8a955a6f2f3191b1d58b75a8fb35890d1bee744e73959fdb)

Treat future capabilities as domain-modeling opportunities

Liu’s broader claim is that structured prompting shifts the work from improvising better instructions toward **domain modeling**. Objects can carry per-object instructions, nested or recursive structures, and behavior that allows generated data to integrate with established software. Once a model produces a graph, workflow, or plan, ordinary code can traverse it or dispatch it to a system such as Airflow instead of relying on an unconstrained loop. [10:50](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=650s)

He also identifies **structured evaluation** as an area of ongoing experimentation: one interface might assess whether a response is mean while another examines the distribution of numerical attributes and evaluates them against explicit expectations. The presentation characterizes this as open work rather than a completed or universally solved evaluation system. [16:35](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=995s)

Finally, Liu offers multimodal and generative interfaces as prospective applications rather than established results. He imagines extracting image bounding boxes alongside product-search queries, then rendering an interface element for each region, and extends the idea to generated interfaces over images or audio. These examples reinforce the central thesis: the useful unit is not merely a fluent response, but a structured object that existing software can inspect and act on. [16:35](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=995s)

### Related talks

- [Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley](https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems) Frank Coyle
- [Production-Ready RAG: Retrieval, Evaluation, and Failure Analysis](https://ai.engineer/talks/TRjq7t2Ms5I-production-ready-rag) Jerry Liu
- [GraphRAG: The Marriage of Knowledge Graphs and RAG: Emil Eifrem](https://ai.engineer/talks/knDDGYHnnSI-graphrag) Emil Eifrem

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=0s) [upbeat music] Hey, guys.

[0:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=15s) So I didn't know I was gonna be one of the keynote speakers, so this is probably gonna be the most reduced scope talk of today. [laughing] I'm talking about type hints. [laughing]

[0:24](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=24s) And in, in particular, I'm talking about how Pydantic might be all you need to build with language models. In particular, I wanna talk about structured prompting, which is the idea that we can use objects to define what we want back out rather than kind of praying to the LLM gods that the comma is in the right place

[0:39](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=39s) and the bracket was closed. So everyone here basically kinda knows or at least agrees that large language models are kind of eating software. But what this really means in production is ninety percent of the applications you build are just ones where you're asking the language model to output JSON or some structured output that you're parsing with a

[0:58](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=58s) regular expression and, and that experience is pretty terrible. And the reason this is the case is because we really want language models to be backwards compatible with the existing software that we have.

[1:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=68s) You know, codegen works, but a lot of the systems we have today are systems that we can't change.

[1:14](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=74s) And so, yeah, the idea is that although language models were introduced to us through ChatGPT, most of us are actually building systems and not chatbots. We wanna process input data, integrate with existing systems via APIs or schemas that we might not have control over.

[1:29](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=89s) And so the goal for today is effectively introduce OpenAI function calling, introduce Pydantic, then introduce Instructor and Marvin as a library to make u- using Pydantic to prompt language models much easier.

[1:41](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=101s) And what this gets us is, uh, you know, better validation, makes your code a little bit cleaner, and then afterwards I'll talk over some design patterns that I've uncovered and some of the applications that we have.

[1:53](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=113s) Um, this is basically almost everyone's experience here, right? Like, you know, Riley Goodside had a tweet about asking to get JSON out of Bard, and the only way you could do it was to threaten to take a human life, and that's not code I really wanna commit into my repos. [laughing]

[2:07](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=127s) And then when you do ask for JSON, you know, maybe it works today, but maybe tomorrow instead of getting JSON you're gonna get like, "Okay, here you go. Here's some JSON."

[2:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=135s) And then again, you kind of pray that the JSON's parsed correctly. And I don't know if you noticed, but here user is a key for one query and username is a key for another, and you would not really notice this unless you had, like, good logging in place.

[2:27](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=147s) But really, this should not happen to begin with, right? Like, you shouldn't have to, like, read the logs to figure out that the passwords didn't match when you're signing up for an account.

[2:36](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=156s) And so what this means is our prompts and our schemas and our outputs are all strings. We're kind of writing code in TextEdit rather than an IDE where you could, you know, get linting or type checking or syntax highlighting.

[2:50](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=170s) And so OpenAI function calls somewhat fix this, right? We get to define a JSON Schema of the output that we want, and OpenAI will do a better job in placing the JSON somewhere that you can reliably parse out.

[3:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=184s) So instead of going from string to string to string, you get string to dict to string, and then you still have to call json.loads, and again, you're kind of praying that everything is in there.

[3:13](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=193s) And a lot of this is kind of praying to the LLM gods. Um, on top of that, like, if this code was committed to any repo I was managing, like, I would be pissed, [chuckles] right?

[3:24](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=204s) Complex data structures are already difficult to define, and now you're working with the dictionary of json.loads, and that also feels very unsafe 'cause you get missing keys, missing values, and you get hallucinations, then maybe the keys are spelled wrong and you're, you're missing an underscore, and you get all these issues.

[3:40](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=220s) And then you end up writing code like this. And this works for, like, name and age and email, then you're checking if something is a bool by parsing a string.

[3:48](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=228s) It gets really messy and, and what H- Python has done to solve this is use Pydantic.

[3:54](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=234s) Pydantic is a library that do data model validation very similar to dataclasses. It is powered by type hints. It is, has really great model and field validation. It has seventy million downloads a month, which means it's a library that everyone can trust and use and know that it's gonna be maintained for a long period of time.

[4:11](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=251s) And more importantly, it outputs JSON Schema, which is how you communicate with OpenAI function calling. And so the general idea is that we can define an object like delivery, say that the timestamp is a datetime and the dimensions is a tuple of ints.

[4:25](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=265s) And even if you pass in a string as a timestamp and a list of strings as tuples, everything is parsed out correctly. This is all the code we don't wanna write.

[4:33](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=273s) This is why there's seventy million downloads. More interestingly, timestamp and dimensions are now things that your IDE is a-aware of. They know the type of that. You get autocomplete and spell checking.

[4:43](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=283s) Again, just more bug-free code. And so this really wa- brings me to the idea of structured prompting, 'cause now your prompt isn't a, you know, triple quoted string. Your prompt is actual code that you can look at, you can review.

[4:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=299s) And everyone has written a function that returns a data structure, right? Everyone knows how to manage code like this instead of doing the migration of JSON schemas in the one-shot examples.

[5:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=308s) You know, I've done database migrations. I know how some of these things work. And more importantly, we can program this way. And so that's why I built a library called Instructor a while ago, and the idea here is just, just to make OpenAI function calling super useful.

[5:21](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=321s) So the idea is you import instructor, you patch the completion API. Uh, debatable if this is the best idea. But ultimately, you define your Pydantic object, you set that as the response model of that create call, and now you're guaranteed that that response model is the type of the en-entity that you extract.

[5:40](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=340s) So again, you get nice autocomplete, you get type safety. Really great.

[5:46](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=346s) I would also wanna mention that this only works for OpenAI function calling. If you wanna use a more, uh, comprehensive framework to do some of this Pydantic work, I think Marvin is a really great, uh, library to try out.

[5:57](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=357s) Uh, they, they give you access to more, uh, language models and more capabilities above this, uh, response.

[6:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=364s) But the general idea here isn't that this is gonna make your JSON come out better, right? The idea is that when you define objects, you can define nested references, you can define methods of the behavior of that object, you can return instances of that object instead of dictionaries.

[6:18](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=378s) And you're gonna write cl- cleaner code and code that's gonna be easier to maintain as they're passed through different systems.

[6:25](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=385s) And so here you have, for example, a BaseModel, but you can add a method if you want to. You could define the same class but with an address key.

[6:32](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=392s) You can then define new classes like best friend and friends, which is a list of user details. Like, if I was to write this in JSON Schema to make a POST request, it would be very unmanageable, but this makes it a lot easier.

[6:43](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=403s) On top of that, when you have docstrings, the docstrings are now a part of that JSON Schema that is sent to OpenAI.

[6:50](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=410s) And this is because the model now represents both the prompt, the data, and the behavior all in one, right? You want good docstrings, you good want f- you good-- You want good field descriptors, and it's all part of the JSON Schema that you send.

[7:03](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=423s) And now your code quality, your prompt quality, your data quality are all in sync. There's just one thing you wanna manage and one thing you wanna review. And what that really means is that you need to have good variable names, good descriptions, and good documentation.

[7:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=435s) And this is something we should have anyways.

[7:20](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=440s) You can also do some really cool things with Pydantic without language models. For example, you can define a validator. Here I define a function that takes in a value.

[7:27](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=447s) I check that there is a string in that value, and if it's not, I return a lowercase version of that 'cause that just might be how I wanna parse, parse my data.

[7:35](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=455s) And when you construct this object, you get an error back out, right? We're not gonna fix it, but we get a validation error, something where we can catch reliably and understand.

[7:43](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=463s) But then if you introduce language models, you can just import the LLMValidator, and now you can have something that says like, "Don't say mean things." And then when you construct an object that has something that says that the meaning of life is to be evil and steal things, you're gonna get a validation error and an error message.

[8:00](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=480s) And this error message, "The statement is objectionable," is actually coming out of a language model API call. It's using Instructor under the hood to define that.

[8:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=488s) But, you know, it, it's not enough to actually just point out these errors. You also wanna fix that. And so the easy way of doing that in Instructor is to just add max_retries,

[8:17](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=497s) right? Now what we do is we'll append the err- the message that you had before, but then we can also capture all the validations in one shot, send it back to a language model, and try again, right?

[8:27](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=507s) But the idea here that this isn't like prompt chain, this isn't, this isn't constitutional AI. Here we just have validation, error handling, and then re-asking, and these are just separate systems in code that we can manage.

[8:39](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=519s) If you want something to be less than ten characters, there's a character count validator. If you wanna make sure that a name is in a database, you can just add a POST request if you want to.

[8:47](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=527s) But this is just classical code again. This is the backwards compatibility of language models.

[8:52](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=532s) But we can also do a lot more, right? Uh, structured prompts get you structured outputs. But ideally, the structure actually helps you structure your thoughts. So here's another example.

[9:02](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=542s) Uh, it's really important for us to give language models the ability to have an escape hatch and say that it doesn't know something or can't find something. And right now, most people will say something like, "Return I don't know in all caps.

[9:14](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=554s) Check if I don't know all caps in string." Right? Uh, sometimes it doesn't say that. It's very difficult to manage. But here you see that I've defined user details with an optional role that could be None.

[9:26](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=566s) But the entity I wanna extract is just maybe a user. It has a result that's maybe a user and then an error and an error message. And so I can write code that looks like this.

[9:36](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=576s) I get this object back out. It's a little bit more complicated, but now I can kind of program with language models in a way that feels more like programming and less like chaining, for example.

[9:47](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=587s) Right? Um, we can also define reusable components. Here I've defined a work time and a leisure time as both a time range, and the time range has a start time and an end time.

[9:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=599s) If I find that this is not being parsed correctly, what I could do is actually add chain of thought directly in the t- the time range component. And now I have modularity in how, some, in some of how, uh, in some of these features.

[10:12](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=612s) And you can imagine having a system where in production you, uh, disable that chain of thought field and then in put, in, in testing you add that to figure out what's the latency or performance trade-offs.

[10:24](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=624s) You could also extract arbitrary values, right? Here I define a property called key and value, and then I wanna extract a list of properties, right? You might wanna add a prompt that says, "Make sure the keys are consistent over those properties."

[10:35](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=635s) We can also add validators to make sure that's the case and then re-ask when that's not the case. If I want, you know, only five properties, I could add an index to the property key and just say, "Well, now count them out.

[10:45](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=645s) And when you count to five, stop." And you're gonna get much more reliable outputs.

[10:50](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=650s) Uh, some of the things that I find really interesting with this kind of method is prompting data structures. Here I have user details, age, name as before, but now I define an ID and a friends array, which is a list of IDs.

[11:02](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=662s) And if you prompt that well enough, you can basically extract like a network out of this data str- out of your data.

[11:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=668s) So, you know, we've seen that structured prompting kinda gives you really useful components that you can reuse and make modular. Um, and the idea again here is that we wanna model both the prompt, the data, and the behavior.

[11:19](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=679s) Here I haven't mentioned too many methods that you could act on this object, but the idea is almost like, you know, when we go from C to C++, the thing we get is object-oriented programming, and that makes a lot of things easier.

[11:29](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=689s) And we've learned our lessons with object-oriented programming. And so if we do the right track, uh, I think we're gonna get a lot more productive development out of these language models.

[11:37](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=697s) And the second thing is that these language models now can output data structures, right? That you can like pull up your old like LeetCode textbooks or whatever and, and actually figure out, like, traverse these graphs, for example, process this data in a useful way.

[11:49](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=709s) And so now they can represent, you know, knowledge, workflows, and even plans that you can just dispatch to a classical computer, uh, computer system, right? You can create the data that you wanna send to Airflow rather than doing this for loop hoping it terminates.

[12:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=724s) And so now I think I have about six minutes, so I'll go over some advanced applications. Um, these are actually fairly simple. I have some more documentation if you wanna see that later on, but, um, let's, let's go over some of these examples.

[12:14](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=734s) So the first one is RAG. I think-

[12:17](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=737s) When we first started out, a lot of these systems end up being systems where we embed the user query, make a vector database search, return the result, and then hope that those are good enough.

[12:25](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=745s) But in, in practice, you might have multiple backends to search from. Maybe you want to rewrite the user query. Maybe you want to decompose that user query, right? If you want to ask something like what, what was something that was recent, you need to have time filters.

[12:37](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=757s) And so you could define that as a data structure, right? The search type is email or video. Search has a title, a query, a before date, and a type.

[12:46](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=766s) And then you can just implement the execute method that says, you know, if type is video, do this. If email, do that. Really simple. And then what you want to extract back out is multiple searches.

[12:55](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=775s) Like, give me a list of search queries. And then you can write some, like, asyncio to map across these things.

[13:02](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=782s) And now, because all the prompting is embedded in the data structure, your prompt that you send to OpenAI is very simple. You're a helpful assistant, segment the search queries.

[13:11](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=791s) And then what you get back out is this ability to just have an object that you can program with in a way that you've managed sort of, like, all your life, right?

[13:19](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=799s) Something very s- straightforward. But you can also do something more interesting. You can then plan, right? Before we talked about, like, extracting a social network, but you can actually just produce the entire DAG.

[13:30](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=810s) Here, I had the same graph structure. All right? It's an ID, a question, and a list of dependencies where I have a lot of information in the description here, and that's basically the prompt.

[13:40](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=820s) And what I want back out is a query plan.

[13:43](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=823s) So now, if you send it to a query planner that says, like, you're a helpful query planner, like, build out this query. You can ask something like, what is the difference in populations of Canada and Jason's home country?

[13:52](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=832s) And then what you can see is, you know what, like,

[13:55](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=835s) if I'm good at LeetCode, I could query the first two in parallel because there are no dependencies, and then wait for dependency th-three to merge, and then wait for four to merge those two.

[14:05](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=845s) But this requires one language model call, and now it's just traditional RAG. And if you have an IR system, you get to skip this for loop of agent queries.

[14:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=855s) You know, an example that was really popular on Twitter recently was extracting knowledge graphs. You know, same thing here. Here, what I've done is I've made sure that the data structure I model is as close as possible to the Graphviz, uh, visualization API.

[14:29](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=869s) What that gets me is really, really simple code that does basically the creation and visualization of a graph. I've just defined things one-to-one to the API, and now what I can do is if I ask for something that's very simple, like, you know, give me the description of quantum mechanics, you can get a graph out, right?

[14:47](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=887s) That- that's basically in, like, 40 lines of code because what you've done is you've modeled the data structure Graphviz needs to make the visualization. And we're, we're kinda trying to couple that a lot more.

[14:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=899s) This is a more advanced example, so don't feel bad if you can't follow this one. But here what I've done is I've done a QuestionAnswer. It's a question and an answer, and the answer is a list of facts.

[15:09](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=909s) And what a fact is, is it's a fact as a statement and a substring quote from the original text. I want multiple quotes as a substring of the original text.

[15:18](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=918s) And then what my validators do is it says, you know what? For every quote you give me, validate that it exists in the text chunk. If it's not there, throw out the fact.

[15:28](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=928s) And then the validator for QuestionAnswer says, only show me facts that have at least one substring quote from the original document. So now I'm trying to encapsulate some of the business logic of not hallucinating, not by asking it to not hallucinate, but actually trying to figure out, like, what is the, like, para- like, the paraphrasing detection

[15:46](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=946s) algorithms to, to identify the, what the quotes were. And what this means is instead of being able to say that the answer was in page seven, you can say the answer was this sentence, that sentence, and something else, and I know they exist in the text chunks.

[16:01](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=961s) And so I think what we end up finding is that, uh, as language models get more interesting and more capable, we're only gonna be limited in, in the creativity that we can have to actually prompt these things, right?

[16:13](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=973s) Like, you can have instructions, uh, per object. You can have, like, recursive structures, right? It, it, it goes into domain modeling more than it goes to prompt engineering. And again, now we can use the code that we've always used.

[16:28](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=988s) If you want more examples, I have a bunch of examples here on different kinds of applications that I've had with some of my consulting clients. Um, yeah, I think these are some really useful ones.

[16:37](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=997s) And I'll go to the next slide, which is... [gasps]

[16:40](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1000s) This doesn't have the P-- uh, the QR code. That's fine. [laughs]

[16:45](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1005s) The updated slide has a QR code, but instead you can just visit jxnl.github.io/instructor. I also wanna call out that, uh, we're also experimenting with a lot of different UIs to do this structured evaluation, right?

[16:57](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1017s) Where, um, you might wanna figure out whether or not one response was mean, but you also want to figure out what the a- distribution of floats was for a different attribute and be able to write evals against that.

[17:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1028s) And I think there's a lot of really interesting open work to be done, right? Like, right now we're doing very simple things around extracting graphs out of documents. You can imagine a world where we have multimodal, in which case you could be extracting bounding boxes, right?

[17:21](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1041s) Like, one application I'm really excited about is being able to say, given an image, draw the bounding box for every image and the search query I would need to go on Amazon to buy this product.

[17:30](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1050s) And then you can really instantly build a UI that just says, you know, for every bounding box, render a modal, right? You can have, like, generative UI over images, over audio.

[17:39](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=1059s) I think in general it's gonna be a, a very exciting space to play more with, uh, structured outputs. Thank you. [audience applauding] [upbeat music]
