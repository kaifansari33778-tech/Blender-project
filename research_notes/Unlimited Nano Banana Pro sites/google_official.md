# Google's own ways to get Nano Banana Pro (Gemini 3 Pro Image), and how close each comes to unlimited, as of 12 Dec 2026

Research date: 2026-12-12. Method: WebSearch (extended) snippets only. support.google.com, ai.google.dev and other Google pages could not be fetched (ENOTFOUND), so almost every number below comes from secondary sites quoting Google's pages. Treat numbers as "reported", not verified against the live Google page.

**Big context change (Dec 2026):** Google launched **Nano Banana 3** on **8 Dec 2026** ([9to5Google, 2026-12-08](https://9to5google.com/2026/12/08/nano-banana-3-launch/); [blog.google](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/); [Android Authority](https://www.androidauthority.com/google-gemini-nano-banana-3-3743990/)). Nano Banana Pro is now a legacy or "Redo with Pro" option, and several sources say it **retires from Google Flow on 22 Dec 2026**. Any "unlimited Nano Banana Pro" plan has a short shelf life.

## Q1. Daily or weekly Nano Banana Pro limits per plan, fallback, and compute-based limits

### Takeaway
The Gemini app no longer publishes fixed per-day Nano Banana Pro counts. Since mid-May 2026 its limits are compute-based: they refresh every 5 hours until a weekly cap is hit, with plan multipliers (Plus 2x, Pro 4x, Ultra 5x or 20x Pro). Free users reportedly get no Pro at all, only Nano Banana 2/2.1/3. Pro is reached through "Redo with Pro" on AI Pro and Ultra. Flow is the only place with a published per-day Pro table.

### Cited Findings
**Gemini app, compute-based limits (current)**
- Since about 17–19 May 2026, Gemini app limits are based on compute (prompt complexity, model and features used, chat length), not a fixed prompt count. "Your limit refreshes every 5 hours until you reach your weekly limit" (quoted from Google's help page). Users can check this in Settings > Usage Limits — [PCWorld](https://www.pcworld.com/article/3142744/google-just-made-big-changes-to-gemini-usage-limits.html); [ai-toolbox.co](https://www.ai-toolbox.co/gemini-management-and-productivity/gemini-usage-limits-2026); [costgoat reset tracker, Dec 2026](https://costgoat.com/resets/gemini); [theintersect.ai](https://theintersect.ai/blog/gemini-usage-limits)
- Reported plan multipliers: AI Plus 2x free, AI Pro 4x free, AI Ultra 5x or 20x AI Pro, depending on the Ultra plan — [toolcolumn](https://www.toolcolumn.com/learn/gemini-usage-limits-by-plan); [techjacksolutions (Nano Banana 3)](https://techjacksolutions.com/ai-tools/google-gemini/nano-banana-3/)
- One secondary source says image generation still resets daily, unlike chat. This is not confirmed — [ai-toolbox.co](https://www.ai-toolbox.co/gemini-management-and-productivity/gemini-usage-limits-2026)
- For Nano Banana 3, the only number Google publishes is images per prompt: up to 4, or up to 10 on AI Pro and Ultra. Google gives no images-per-day figure — [techjacksolutions](https://techjacksolutions.com/ai-tools/google-gemini/nano-banana-3/); [dev.to](https://dev.to/alanwest/is-nano-banana-3-free-yes-in-the-gemini-app-no-in-the-api-paid-tier-only-43k4)
- AI Pro and Ultra subscribers get Nano Banana Pro through a "Redo with Pro" option. Free and AI Plus accounts do not — [dev.to summary of Nano Banana 3 coverage](https://dev.to/alanwest/is-nano-banana-3-free-yes-in-the-gemini-app-no-in-the-api-paid-tier-only-43k4); [datastudios](https://www.datastudios.org/post/google-nano-banana-free-vs-pro-daily-quotas-resolution-caps-pricing-tiers-and-partner-bundles)
- One report says Google printed the AI Pro cap as up to 100 Nano Banana 2 images plus 100 Nano Banana Pro redos a day until 19 May 2026, and that Google's pages have listed no number since. Another report says Google's help page now lists Pro for AI Ultra only, at up to 500 a day — [whizi.io](https://whizi.io/resources/gemini-image-generation-limit/); [aliteq](https://aliteq.com/is-nano-banana-pro-free). Both are single third-party accounts.

**Gemini app, past figures (history only)**
- Nov 2025 launch: free users got about 3 Pro images a day, cut to about 2 a day in late Nov/Dec 2025 — [AOL / Tom's Guide](https://www.aol.com/articles/google-cuts-free-nano-banana-150520578.html); [aifreeapi](https://www.aifreeapi.com/en/posts/nano-banana-pro-2-images-per-day-limit)
- AI Pro was then 100 Pro images a day and Ultra about 1,000 a day. Sources conflict on 100 vs 1,000 for Pro. At the cap, the app fell back to the standard Nano Banana model ("Once that quota is used up, it automatically switches to the previous standard model") — [aifreeapi rate limits](https://www.aifreeapi.com/en/posts/nano-banana-pro-rate-limits); [note.com explainer](https://note.com/_kanae_k_/n/n722a4125e717?hl=en)
- After Nano Banana 2 shipped (26 Feb 2026), free-tier image generation runs on Nano Banana 2, not Pro, and Free shows Pro redos as "None" — [notebooklm-to-pdf.com](https://notebooklm-to-pdf.com/blog/is-nano-banana-pro-free); [whizi.io](https://whizi.io/resources/gemini-image-generation-limit/)
- Users in Google's own community forum reported Pro and Workspace accounts hitting the cap after about 6–10 Pro images in a day. They described the caps as dynamic and dependent on load — [Gemini Community thread](https://support.google.com/gemini/thread/405966709?hl=en&msgid=407307006); [Gemini Community thread 2](https://support.google.com/gemini/thread/394312003/dropped-numbers-on-nano-banana-pro-daily-limits-for-pro-subscribers?hl=en)

**Google Flow (the only published per-day Pro table)**
- The Flow help page, as captured in search snippets, lists Nano Banana Pro: no AI plan, up to 20 a day; AI Plus and Pro, up to 100 a day; AI Ultra, up to 500 a day. Generating and upscaling images in Flow does not use Flow or AI credits. Each plan has a daily limit per model. Nano Banana 2.1 and 2 Lite share a pool of up to 400 a day with no plan, and up to 1,000 a day on Plus, Pro and Ultra — [Google Flow Help](https://support.google.com/flow/answer/16729550?hl=en)
- Newer reports (Dec 2026) say Flow now lists Pro for **AI Ultra only, up to 500 a day, until it retires on 22 Dec 2026**. Free Flow users get up to 20 Nano Banana 3 images a day instead — [Medium, Dec 2026](https://medium.com/@jins5677/how-to-use-nano-banana-3-20-free-images-a-day-in-google-flow-how-it-differs-from-nano-banana-pro-22287fba81dc); [aliteq](https://aliteq.com/is-nano-banana-pro-free); [whizi.io](https://whizi.io/resources/nano-banana-pro-free/); [felloai Flow](https://felloai.com/google-flow/)
- Reported Nano Banana 3 limits in Flow on AI Plus or Pro: 150 a day at 1K, 75 at native 2K, 500 2K upscales — [ppc.land](https://ppc.land/google-flow-adds-nano-banana-3-taking-image-upscaling-to-8k/) (summary snippet; Google has not fully published these)
- Monthly Flow/AI credits by plan (used for video, not images): Plus 200, Pro 1,000, Ultra $99.99 10,000, Ultra $199.99 25,000 — [felloai Flow](https://felloai.com/google-flow/) (secondary)

**Workspace**
- Nano Banana Pro rolled out to Workspace in Slides, Vids, the Gemini app and NotebookLM in Nov 2025 — [Workspace Updates blog, Nov 2025](https://workspaceupdates.googleblog.com/2025/11/workspace-nano-banana-pro.html); [Workspace blog November drop](https://workspace.google.com/blog/product-announcements/november-workspace-drop-nano-banana-pro-in-slides-vids-and-more)
- One unverified, garbled source says some Workspace editions get only "three Pro redos a day" — [aliteq](https://aliteq.com/nano-banana-pro-not-working)

### Inferences
- Fallback: in the Gemini app, Nano Banana 2, 2.1 and now 3 are the default models. Pro is an opt-in redo, so hitting the Pro cap leaves you on the default model rather than blocking you. This matches the documented 2025 fallback behaviour.
- The weekly compute cap means no Gemini app tier is truly unlimited. Ultra comes closest.

### Gaps
- I could not read the live support.google.com Gemini Apps limits page (16275805), so the current per-tier Nano Banana Pro redo numbers in the Gemini app (Dec 2026) are unconfirmed.
- I found no official statement on whether Nano Banana Pro is also being retired from the Gemini app and API, not just Flow. One source says the API's stable Pro model has no announced shutdown date ([toolcolumn](https://www.toolcolumn.com/learn/nano-banana-2-1-vs-nano-banana-pro)).
- Official Workspace per-edition image limits were not found.

## Q2. Resolution and watermark per surface

### Takeaway
Nano Banana Pro natively supports 1K, 2K and 4K. The API and AI Studio give 4K (paid). Consumer apps reportedly cap free use at lower resolution. All outputs carry an invisible SynthID watermark. The visible Gemini sparkle appears on free and AI Pro images and was removed for Ultra and AI Studio (per the Nov 2025 launch post).

### Cited Findings
- Launch post (20 Nov 2025): SynthID is embedded in all outputs. The visible Gemini sparkle stays on free and AI Pro images, and is removed for Google AI Ultra subscribers and in Google AI Studio — [blog.google Nano Banana Pro](https://blog.google/innovation-and-ai/products/nano-banana-pro/)
- Nano Banana Pro offers "2K" and 4K resolutions and a wide range of aspect ratios — [GSMArena](https://m.gsmarena.com/google_launches_nano_banana_pro_based_on_gemini_3-amp-70390.php)
- Free-tier ceiling reported at 1K. 4K requires a paid plan or the API — [notebooklm-to-pdf.com](https://notebooklm-to-pdf.com/blog/is-nano-banana-pro-free)
- A community post says there is no setting in Gemini to turn off the visible logo, even for subscribers. This conflicts with the launch post's Ultra exception — [Gemini Community](https://support.google.com/gemini/thread/398171324/prevent-or-get-rid-of-gemini-logo-on-nano-bananas-pro-downloaded-image?hl=en)
- Nano Banana 3 (Dec 2026) generates natively at 1K and 2K, with upscaling to 4K and 8K, and adds layered SVG export via the API and Flow — [Android Authority](https://www.androidauthority.com/google-gemini-nano-banana-3-3743990/); [ppc.land](https://ppc.land/google-flow-adds-nano-banana-3-taking-image-upscaling-to-8k/)

### Inferences
- The Gemini app download cap of 2K was not confirmed by any snippet. For guaranteed 4K Pro output, the paid API, Vertex AI or AI Studio with a paid key is the reliable route.

### Gaps
- The exact Gemini app download resolution per tier in Dec 2026 is unconfirmed.
- Whether Flow outputs carry a visible watermark is unconfirmed.

## Q3. Is any Google surface effectively unlimited?

### Takeaway
No. Flow on Ultra (up to 500 Pro images a day, no credits charged) is the closest consumer option, and it ends 22 Dec 2026. The only truly uncapped route is the paid Gemini API or Vertex AI: pay per image, limited only by rate limits and budget. AI Studio no longer has a free Pro tier.

### Cited Findings
- **Gemini API pricing for gemini-3-pro-image:** Standard is $0.134 per 1K or 2K image and $0.24 per 4K image. Batch and Flex are half price: $0.067 per 1K or 2K and $0.12 per 4K. Priority is about $0.242 per 1K or 2K and $0.432 per 4K. Pro is **not available on the free API tier** — [aifreeapi pricing (checked Mar 2026)](https://www.aifreeapi.com/en/posts/gemini-3-pro-image-preview-pricing); [benchlm](https://benchlm.ai/media-pricing/nano-banana); [usagebox](https://usagebox.com/articles/nano-banana-pro-api-pricing-cost-per-image-2026); [laozhang blog](https://blog.laozhang.ai/en/posts/nano-banana-api-pricing-free-vs-pro)
- Batch trades real-time responses for a processing window of up to 24 hours — [aifreeapi](https://www.aifreeapi.com/en/posts/gemini-3-pro-image-preview-pricing) (Feb 2026)
- Vertex AI: I found no separate Vertex price in snippets. Sources treat it as the same per-image rates. Nano Banana 3 is generally available on Vertex/Gemini Enterprise as `gemini-nano-banana-3` — [Google Cloud docs](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3); [Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/announcing-nano-banana-3)
- **AI Studio:** Google's API pricing now lists no free tier for any Nano Banana model. AI Studio needs a paid API key or an AI Pro or Ultra subscription — [dev.to](https://dev.to/alanwest/is-nano-banana-3-free-yes-in-the-gemini-app-no-in-the-api-paid-tier-only-43k4); [i10x](https://i10x.ai/news/nano-banana-3-launch-gemini-api-pricing-8k-layers-availability). Past: at the Nov 2025 launch, some free AI Studio usage existed. Older "unlimited free in AI Studio" posts predate this — [note.com (old)](https://note.com/fujin_metaverse/n/n18e57e3ea32d?hl=en)
- Nano Banana 3 API costs about $0.034 per 1K image, the same as Nano Banana 2.1, and about $0.34 per 8K image. It is paid tier only — [i10x](https://i10x.ai/news/nano-banana-3-launch-gemini-api-pricing-8k-layers-availability); [datastudios](https://www.datastudios.org/post/google-nano-banana-3-layer-editing-api-0-034-per-image)
- Flow on Ultra: up to 500 Pro images a day at 0 credits, Ultra-only, until 22 Dec 2026 — [aliteq](https://aliteq.com/is-nano-banana-pro-free); [Medium](https://medium.com/@jins5677/how-to-use-nano-banana-3-20-free-images-a-day-in-google-flow-how-it-differs-from-nano-banana-pro-22287fba81dc)

### Inferences
- At batch 4K pricing, about 1,000 Pro images cost about $120 on the API. For one heavy user, this may be cheaper than Ultra, depending on volume.

### Gaps
- I could not see Vertex AI's official per-image prices or any extra Vertex batch discount directly.
- Gemini API rate limits (RPM/IPD) per paid tier for Pro were not found.

## Q4. Other surfaces (Whisk, NotebookLM, Slides/Vids, Photos, Mixboard)

### Takeaway
Whisk is gone (shut down 30 Apr 2026, merged into Flow). NotebookLM, Slides "Help me visualize", Vids and Mixboard all got Nano Banana Pro in Nov 2025, with no published separate quotas. These are task-specific, not bulk image generators, and are likely moving to Nano Banana 3.

### Cited Findings
- Whisk was discontinued on 30 Apr 2026 and its features moved to Flow (after the Feb 2026 Labs consolidation). The old URL shows a service-ended page in the EU, UK, **India** and Indonesia — [Gemini Community thread](https://support.google.com/gemini/thread/417575992/request-to-keep-whisk-available?hl=en); [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/1411/google-whisk-shuts-down-april-30-flow-migration); [whiskaitool](https://www.whiskaitool.com/articles/whisk-has-moved-to-flow)
- Slides "Help me visualize", Vids ("Create images" plus "Thinking"), NotebookLM infographics and Mixboard presentations all use Nano Banana Pro. The launch list also includes Flow, AI Mode in Search, Vertex, AI Studio, Stitch, Ads, Firebase and Antigravity — [Workspace Updates, Nov 2025](https://workspaceupdates.googleblog.com/2025/11/workspace-nano-banana-pro.html); [blog.google where to use](https://blog.google/products/gemini/where-to-use-nano-banana-pro/); [Chrome Unboxed](https://chromeunboxed.com/here-are-all-the-places-you-can-use-nano-banana-pro-googles-ai-image-powerhouse/)
- Nano Banana 3 rollout (Dec 2026) covers the Gemini app, Search, Flow, Antigravity, Gemini Notebook, Google Pics and Workspace, with some features limited by tier — [Android Authority](https://www.androidauthority.com/google-gemini-nano-banana-3-3743990/)

### Gaps
- I found no source on Nano Banana Pro in Google Photos specifically. The search returned "Google Pics" for Nano Banana 3 only.
- I found no published per-day quotas for NotebookLM, Slides, Vids or Mixboard image generation.

## Q5. Promos running in December 2026 (India and South Asia)

### Takeaway
Free AI Pro for Indian students has ended (it ended 15 Sep 2025). The current Indian student offer is **free Google AI Plus for 12 months, redeem by 31 Dec 2026**, then ₹399 a month. AI Plus gives no Nano Banana Pro in the Gemini app (no "Redo with Pro"), but did give up to 100 Pro a day in Flow per the older Flow table. Discounted AI Pro for students and carrier bundles (Jio) are reported routes to Pro.

### Cited Findings
- Indian university students aged 18 and over: AI Plus free for 12 months (then ₹399 a month), redemption deadline 31 Dec 2026. Free AI Pro for Indian students ended 15 Sep 2025. A free AI Pro year is described as "eligible students in the U.S. only" — [technicaladda](https://www.technicaladda.in/gemini-pro-free-for-students-india/); [sunnysah.com](https://sunnysah.com/insights/google-gemini-ai-pro-free-for-students-india); [madrobot.blog, 2026-11-09](https://madrobot.blog/2026/11/09/gemini-student-offer-free-year-last-date/)
- Students can get AI Pro at a reduced price for up to 4 years. One source says up to 70% off — [sunnysah.com](https://sunnysah.com/insights/google-gemini-ai-pro-free-for-students-india)
- Jio Unlimited 5G users aged 18 and over reportedly get AI Pro free for 18 months (single source). Pixel 11 Pro reportedly includes 6 months of AI Pro — [worthbuying.in](https://worthbuying.in/google-ai-pro-free/); [aitoolanalysis](https://aitoolanalysis.com/google-ai-pro-free/)
- Whisk is unavailable in India (service-ended page) — [whiskaitool](https://www.whiskaitool.com/articles/whisk-has-moved-to-flow)
- Free Nano Banana (20 a day) launch in Pakistan was reported — [completeaitraining](https://completeaitraining.com/news/google-launches-free-nano-banana-3-ai-image-generator-in) (source quality unclear)

### Inferences
- For an Indian user, the Jio AI Pro route (if still active) or paid API batch are the realistic Pro paths in Dec 2026. With Pro leaving Flow on 22 Dec, the Flow-on-Plus route for Pro is already reported as closed.

### Gaps
- I could not confirm Jio offer terms or whether it is still open in Dec 2026 from an official Jio or Google page.
- I could not confirm free trials (for example a 1-month AI Pro trial) running in Dec 2026.
