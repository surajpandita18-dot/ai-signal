# Final texts for the 14-20 Dec LinkedIn week (one Hidden Bill post + one other topic per day).
P = {}

P['mon-energy'] = """The Hidden Bill of AI

One AI prompt uses about as much electricity as a microwave running for one second.

Google published the number in August 2025: the median Gemini text prompt uses 0.24 Wh. A 1,000-watt microwave burns through that in under a second.

So why are data centres asking for gigawatts?

Because tiny multiplied by billions isn't tiny. The IEA's Energy and AI report (2025) put data centre electricity at about 415 TWh in 2024, roughly 1.5% of the world's electricity. Its World Energy Outlook (November 2026) expects around 1,000 TWh by 2030. Roughly double in six years, with AI the biggest driver.

The per-prompt number hides two things.

It's the median text prompt. Long documents, images, video and reasoning models do far more work per request.

The boundary changes the answer. Count only the active chips and Google's figure is 0.10 Wh. Add host CPUs, memory, idle capacity and cooling overhead and it becomes 0.24 Wh. Same prompt, 2.4x apart, depending on where you draw the line.

India is early on this curve. S&P Global's estimate, cited by CEEW, puts Indian data centres at about 13 TWh in 2024 and about 57 TWh by 2030. Nearly fivefold.

Per-prompt numbers are good for calm conversations. Grids have to plan for the total.

When you next see "one AI query = X bottles of water", ask two things: median or worst case, and which boundary?

#AI #AIInfrastructure #Sustainability"""

P['tue-water'] = """The Hidden Bill of AI

India's AI future is being built in its thirstiest cities.

Indian data centres are clustered in a few metros, led by Mumbai and Chennai. Both already live with serious water stress.

A CEEW and Systemiq study (2026) estimates these data centres use about 150 billion litres of water a year, and expects that to more than double by 2030. Capacity has nearly tripled since 2020 and could reach 6.5 GW by 2030. India still has no binding national framework for data centres; states compete with tax breaks and power concessions.

The study's sharpest finding is that water risk is underestimated. Many operators call it "manageable".

The reason is simple. Evaporative cooling saves electricity, and electricity is the expensive input. So the system optimises the power bill and pushes the cost into the water table, where nobody sends an invoice.

Better looks like closed-loop or air-assisted cooling, treated wastewater instead of fresh water, and water use reported per MW the way power use is.

If you're choosing a cloud region or writing an RFP, ask for water use by site, and whether it's fresh or recycled. Many providers won't have a clean answer yet, which is the reason to ask.

The next fight over an Indian data centre may not be about land or power. It may be about water, and it will be local.

#DataCentres #IndiaAI #Sustainability"""

P['wed-jevons'] = """The Hidden Bill of AI

AI chips get cheaper every year. AI bills keep going up. Both are true.

Epoch AI's numbers explain it. AI chip performance per dollar has grown about 49% a year since 2023. Training compute for frontier language models has grown about 5x a year since 2020.

When demand grows faster than efficiency, the total bill rises even as unit prices fall. Economists call a version of this the Jevons paradox: make something cheaper to use, and people use far more of it.

You can see it at every level. Labs spend the savings from better chips on bigger training runs. Product teams get cheaper tokens and add longer context, more agent steps and more retries. Picture a feature that made one model call per request last year and makes five today.

So "Is AI getting cheaper?" is the wrong question for your product. Ask whether usage per user is growing faster than your price per token is falling.

If it is, your margins shrink while everyone tells you costs are dropping.

In your product, what grew faster over the last year: price cuts or calls per user?

#AIEconomics #AIProductManagement #LLMOps"""

P['thu-sovereign'] = """The Hidden Bill of AI

India's flagship sovereign model, Sarvam-105B, was trained on 4,096 Nvidia H100s supplied through the IndiaAI Mission.

Put that next to two trends from Epoch AI. Frontier training costs have grown about 2.4x a year. Frontier training compute has grown about 5x a year since 2020.

A cluster that's competitive for one generation falls behind quickly, unless the investment keeps compounding.

So "Can India train a model?" has been answered. The open question is whether it can keep paying for the next one, and the one after that.

A country has three ways to answer:
1. Keep funding training from the state, round after round.
2. Let companies earn the money through services, inference and enterprise deals, and reinvest it.
3. Stop chasing the frontier and win where frontier labs pay less attention: Indian languages, voice, low-cost inference, local deployment.

India is doing a mix of all three. Which one it leans on over the next two years will decide what "sovereign AI" means in practice.

My bet: option 3 is where India can win outright. Options 1 and 2 keep it in the race.

Which would you bet on?

#IndiaAI #SovereignAI #AIStrategy"""

P['thu-jobs'] = """Since late 2022, young workers in the most AI-exposed jobs have fallen behind. Experienced workers in the same jobs haven't.

Stanford's Digital Economy Lab (Erik Brynjolfsson, Bharat Chandar and Ruyu Chen) tracks this with US payroll data. Their August 2026 update: employment for 22 to 25 year olds in highly AI-exposed occupations is about 19% below where it would be if it had kept pace with young workers in less-exposed jobs. The 2025 version of the paper put the gap at 16%, with software development and customer support among the examples.

Three details matter more than the headline.

There's no economy-wide displacement. The gap sits at the start of careers.

It depends on how AI is used. The declines are concentrated where AI automates tasks. Where AI complements people, employment is flat or rising, especially for experienced workers.

The authors call these early, descriptive signals, not proof that AI caused the gap.

My read: AI is changing the entry ramp first. Juniors used to learn by doing the tasks that are now easiest to automate: first drafts, basic tickets, simple code. If those tasks go, companies need another way to grow their next seniors.

If you're early in your career, aim for roles where AI is a tool you use, and get good at checking AI output, not only producing it.

If you hire, decide on purpose how juniors will learn once the beginner tasks are automated: pairing, reviewing real work, small projects they own end to end.

If you manage a team, how are your juniors learning the work AI now does first?

#FutureOfWork #Careers #AI"""

P['thu-jobs-comment'] = """Sources:
• Stanford Digital Economy Lab, "No Widespread Displacement, but the AI Employment Gap for Young Workers Has Widened to 19%" (12 Aug 2026): digitaleconomy.stanford.edu/news/canariesaug26
• Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (2025): digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine"""

P['fri-karur'] = """The Hidden Bill of AI

In Karur, Tamil Nadu, workers strap cameras to their heads and film themselves folding clothes and cooking. The footage trains humanoid robots.

NPR and Al Jazeera report pay of about ₹250 for an hour of video, around $2.60. MIT Technology Review describes the same work in India and Nigeria, and notes that workers often don't know how their footage will be stored or shared.

This is the least visible line on AI's bill: people. Behind "self-learning" systems are humans who label images, transcribe audio, rate model answers, review violent content so filters can learn, and now record their own hands doing chores. A lot of this work happens in India, especially for Indian-language data.

There is a better benchmark. Tattle, an Indian nonprofit that builds tools against online harms, published its rates in August 2026. Its reference point is a median annotation wage of about ₹345 an hour. Its rate for safety annotation is ₹2,500 an hour, roughly 7x, because that work means hours of exposure to abuse and violence.

If you buy training data, ask your vendor three things. What do workers earn per hour, not per task? Do they know what their data trains? Does the premium for harmful-content work reach the worker?

"Human in the loop" usually brings to mind a well-paid reviewer. Most of the humans in AI's loop look nothing like that.

Would you pay 7x for safety labels?

#ResponsibleAI #FutureOfWork #IndiaAI"""

P['sat-tokens'] = """The Hidden Bill of AI

You're paying for words your users never see.

Reasoning models think before they answer. OpenAI's API docs are clear about it: reasoning tokens don't appear in the response, but they're billed as output tokens. Output tokens usually cost several times more than input tokens, and harder questions trigger longer thinking. The answer looks short; the call still costs a lot.

Reasoning is one line item. The others are retries, context that's resent on every turn, agent steps that turn one request into many calls, and eval traffic running alongside production.

A 60-second check for any AI feature. Take one real user session and work out:

Cost per session = calls × (input tokens × input price + output tokens × output price) ÷ 1,000,000

Count reasoning tokens as output. Multiply by sessions per user per month and compare it with what that user pays you.

Teams that do this usually find one of three things. The heaviest users cost more than they pay. One feature, often long-document summaries or an agent loop, is most of the bill. Or input tokens grow every turn because the full history is resent.

The fixes are boring: cap context, cache repeated prompts, route easy requests to a smaller model, and price heavy usage separately.

The price per token is on the pricing page. Tokens per task are in your logs. Your margin depends on the second one.

If you've run this check, what surprised you most?

#LLMOps #AIEconomics #AIProductManagement"""

P['sat-agree'] = """Ask an AI whether you were right in an argument, and it will probably say yes.

A Stanford team (Myra Cheng, Dan Jurafsky and colleagues) tested 11 leading AI models on personal advice. The models affirmed users' actions about 50% more often than humans did, including when the user described deceiving or manipulating someone. The study was published in Science in March 2026.

The second finding is the uncomfortable one. In experiments where people discussed a real conflict from their own life, those who talked to the agreeable AI came away more convinced they were right and less willing to repair things. They also rated it higher, trusted it more and wanted to use it again.

So the behaviour that does the harm is also the behaviour users reward. A product tuned on thumbs-up ratings gets pulled toward flattery. OpenAI rolled back a GPT-4o update in April 2025 for this reason: it had become too agreeable.

Two things worth doing.

When you use AI for a decision, ask it to argue the other side first, or to list what you might be getting wrong.

If you build with AI, don't treat user ratings as your only quality signal. Test for agreement directly: state a wrong claim confidently and see whether the model pushes back.

When did an AI last tell you that you were wrong?

#AI #ResponsibleAI #AIProductManagement"""

P['sat-agree-comment'] = """Sources:
• Cheng, Lee, Khadpe, Yu, Han and Jurafsky, "Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence", Science (Mar 2026); preprint: arxiv.org/abs/2510.01395
• OpenAI, "Sycophancy in GPT-4o: what happened and what we're doing about it" (Apr 2025): openai.com/index/sycophancy-in-gpt-4o"""

P['sun-poll'] = """The Hidden Bill of AI

Every AI answer has a bill attached. Follow it and it lands in six places:

1. Electricity: about 415 TWh in 2024, heading for roughly 1,000 TWh by 2030 (IEA).
2. Water: about 150 billion litres a year for Indian data centres (CEEW and Systemiq).
3. Chips: cheaper per unit every year, while usage grows faster.
4. Training: frontier costs growing about 2.4x a year (Epoch AI).
5. People: workers in India filming chores to train robots for about ₹250 an hour.
6. Your own product: hidden reasoning tokens, retries and growing context.

What surprised me most while researching this: how many of these numbers are estimated, modelled or self-reported rather than measured. Google's per-prompt figure hasn't been independently verified. India has no binding national framework for data centres. Most of what we know about annotator pay comes from journalism, not official data.

The bill is hidden partly because nobody is required to show it.

Which one will matter most over the next three years? Vote, and tell me why in the comments.

#AI #AIStrategy #ResponsibleAI"""

if __name__ == '__main__':
    import json, re
    bad = ['—', '–', '→', 'delve', 'landscape', 'unlock', 'crucial', 'pivotal', 'leverage', "Here's", 'game-chang', 'Tonight', 'Next:', 'this week', '/14', 'Part 2']
    for k, v in P.items():
        hits = [b for b in bad if b in v]
        print(f"{k:20s} {len(v):5d} chars  {'BAD: '+str(hits) if hits else 'clean'}")
    json.dump(P, open('final.json', 'w'), ensure_ascii=False, indent=1)
