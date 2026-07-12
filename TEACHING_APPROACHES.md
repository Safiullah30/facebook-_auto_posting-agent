"""
TEACHING APPROACHES GUIDE

This file explains the 10 diverse teaching approaches used by the EducatorAgent
to ensure EVERY post about the same topic is unique and teaches from a different angle.

Each approach generates content that teaches concepts differently, inspired by how
professional educators (ChatGPT, Claude, Gemini) explain topics.

===== 1. STORYTELLING =====
HOW IT WORKS:
- Tell a narrative about how this technology was created or is used
- Show a problem → solution arc
- Make it relatable and memorable

EXAMPLE - If topic is "Neural Networks":
"Imagine you're teaching a child to recognize dogs. You don't give them rules —
you show them pictures. Lots and lots of pictures. That's how neural networks learn!
Back in the 1940s, scientists wondered: can computers learn like brains? Today, 
neural networks recognize faces, drive cars, and even create art..."

USE WHEN: You want emotional engagement and historical context


===== 2. ANALOGY =====
HOW IT WORKS:
- Compare to everyday objects/activities people already understand
- Use metaphors from cooking, driving, building, sports, etc.
- Makes complex concepts accessible

EXAMPLE - If topic is "Vector Databases":
"Think of a library. Books are organized by topic. When you want romance novels,
the librarian knows where to find them instantly — not by reading every book,
but by knowing the organization system. Vector databases work like this smart librarian,
organizing AI's 'knowledge' so it can find what you need in milliseconds..."

USE WHEN: The topic is technical and needs grounding in familiar concepts


===== 3. BEGINNER FRIENDLY =====
HOW IT WORKS:
- Zero technical background assumed
- Use simple 3-4 word sentences
- Explain WHY something matters before HOW it works
- No jargon

EXAMPLE - If topic is "Embeddings":
"Embeddings are like personality profiles for words. Each word gets a unique score
for different traits: Is it angry? Happy? Concrete? Abstract? Computers use these
scores to understand meaning without reading dictionaries..."

USE WHEN: Topic is complex and audience is general public


===== 4. TECHNICAL DEEP DIVE =====
HOW IT WORKS:
- Go into architecture, mechanisms, mathematics
- Explain the "why" of design choices
- For people who want to understand internals

EXAMPLE - If topic is "Attention Mechanism":
"Attention uses matrix multiplication to create weights. Each token generates 3 vectors:
Query (Q), Key (K), Value (V). Relevance = softmax(QK^T/√d). High scores attend
to that token. This parallelizable design is why transformers scale to billions of parameters..."

USE WHEN: Audience has technical background or wants to go deeper


===== 5. REAL-WORLD IMPACT =====
HOW IT WORKS:
- Focus on WHERE and HOW this technology is used
- Name specific products, companies, applications
- Explain tangible impact on user lives

EXAMPLE - If topic is "RAG (Retrieval-Augmented Generation)":
"ChatGPT can't learn new information after training. But companies use RAG to solve this:
Your medical records + RAG = AI doctors that know YOUR health history.
Court documents + RAG = AI lawyers that cite specific cases.
Your company's docs + RAG = AI that only knows about YOUR products..."

USE WHEN: You want to show practicality and relevance


===== 6. EVOLUTION =====
HOW IT WORKS:
- Tell the historical journey of the concept
- Show how old ideas led to new discoveries
- Discuss what comes next

EXAMPLE - If topic is "Large Language Models":
"2012: Deep learning revolutionized images. 2017: Transformers arrived.
2018: BERT showed language understanding. 2020: GPT-3's scale surprised everyone.
2023-2025: Multimodal models, reasoning, tools. Next? Reasoning + memory + specialization..."

USE WHEN: You want to provide context and predict the future


===== 7. COMPARISON =====
HOW IT WORKS:
- Compare this concept with similar/different ideas
- Highlight what makes it unique
- Use contrasting examples

EXAMPLE - If topic is "Agents vs Chatbots":
"Chatbot: You ask → AI answers. Passive.
Agent: You ask → AI breaks it into steps → Uses tools → Solves independently.
Chatbot: 'Here's information about weather API'
Agent: *actually calls the API, checks weather, tells you directly*
Agents are autonomous problem-solvers. Chatbots are conversation partners."

USE WHEN: Confusion exists between similar concepts


===== 8. PROBLEM SOLVING =====
HOW IT WORKS:
- Start with a real problem
- Show why old solutions didn't work
- Introduce this technology as the answer

EXAMPLE - If topic is "Fine-tuning LLMs":
"PROBLEM: Generic AI doesn't know about YOUR business.
OLD SOLUTION: Hire people to write responses (expensive, slow).
FINE-TUNING SOLUTION: Train AI on your data (cheaper, faster, consistent).
Result: AI that knows your products, policies, tone — exactly like your team!"

USE WHEN: You want to establish necessity and value


===== 9. VISUAL THINKING =====
HOW IT WORKS:
- Describe using spatial/visual language
- Create mental images
- Use metaphors about sight and visualization

EXAMPLE - If topic is "Transformers":
"Imagine words in a circle, all looking at each other.
Each word's 'attention' is a spotlight — bright on important words, dim on others.
The model does this 96 times in parallel layers.
Result: A rich 3D map of meaning relationships, layer upon layer..."

USE WHEN: Topic involves relationships, flows, or structures


===== 10. INTERACTIVE LEARNING =====
HOW IT WORKS:
- Ask rhetorical questions
- Guide readers through thinking
- Make them predict, then reveal

EXAMPLE - If topic is "AI Hallucinations":
"Why would AI 'make up' false information? 🤔
It's NOT lying deliberately. It's predicting the next word based on patterns.
Sometimes patterns mislead: 'X founded Y' appears in data, but maybe with wrong date.
The AI reconstructs: date that feels right to patterns.
How do we fix it? Teach it to say 'I don't know' with confidence training..."

USE WHEN: You want active engagement and participation


===== ROTATION STRATEGY =====

The EducatorAgent automatically rotates through approaches:
1. Never repeats the same approach within 5 recent posts
2. Tracks history to ensure variety
3. Randomly selects from available approaches each time

This ensures:
✓ Same topic taught 10 different ways
✓ Audience learns from multiple perspectives
✓ Posts stay fresh and engaging
✓ Followers see variety, not repetition


===== IMPLEMENTATION =====

In writer_agent.py:
1. EducatorAgent selects an approach
2. Approach hint is added to the LLM prompt
3. Gemini generates post using THAT specific angle
4. Teaching approach is tracked in metadata
5. Same topic gets different approach next time


===== EXAMPLE: "Machine Learning" POST SERIES =====

Day 1 - STORYTELLING:
"Arthur Samuel created checkers-playing AI in 1952. The computer played itself
thousands of times, learning patterns without explicit rules. Today, this idea—
learning from experience—powers everything from Netflix to self-driving cars..."

Day 2 - ANALOGY:
"Traditional programming: You tell the computer every rule.
Machine Learning: You show examples, let it figure out the rules itself.
Like learning to cook: no recipe book, just tasting 100 meals from great chefs..."

Day 3 - BEGINNER FRIENDLY:
"Machine Learning: Computers learn from examples instead of following rules.
Show it cats and dogs. It learns 'what makes a cat a cat.'
Now show it a new cat picture → AI recognizes it.
The MORE examples, the SMARTER it gets!"

Day 4 - REAL-WORLD IMPACT:
"Netflix uses ML to predict what you'll watch.
Banks use ML to catch fraud in real-time.
Your phone's face recognition? ML.
Gmail's spam filter? ML.
Self-driving cars? ML. ML changed everything."

...and so on with remaining approaches.


===== KEY BENEFITS =====

1. NEVER REPETITIVE: Same topic, completely different angle
2. EDUCATIONALLY RICH: Learns multiple perspectives
3. INCLUSIVE: Different learning styles (visual, narrative, technical)
4. ENGAGING: Keeps followers interested even in repeated topics
5. PROFESSIONAL: Like how ChatGPT/Claude/Gemini teach


===== EXTENDING THE SYSTEM =====

To add more teaching approaches, edit educator_agent.py:

TEACHING_APPROACHES.append({
    "name": "your_new_approach",
    "description": "Brief description of the approach",
    "prompt_hint": "How the LLM should structure content using this approach"
})

Then the agent automatically includes it in rotation!
