# Production AI Video Prompt Recipes (2026)

> Copy-pasteable, camera-locked prompt templates tested across **Veo 3 / Veo 3 Fast**, **Kling 2.6/3.0**, **Seedance 1.5 Pro**, and **Video Extend (5s → 15s)** workflows.
> Last verified: **2026-11-29**

## Universal 6-Slot Shot Formula

```text
[Shot & Lens] + [Subject & Wardrobe Lock] + [Single Primary Motion] + [Lighting & Atmosphere] + [Camera Path] + [Audio / Negative Guardrail]
```

**Three rules that eliminate 80% of re-roll credit waste:**
1. **One primary action per 5–8 second clip** — chaining two actions causes limb warping and cut jumps.
2. **Name a real lens & camera rig** (`35mm anamorphic`, `85mm macro`, `steady dolly-in`) instead of vague adjectives (`cinematic`, `ultra realistic`).
3. **Lock continuity anchors before extending** — describe exact background lighting direction and clothing texture so 5s→15s extenders stay coherent.

---

## 1. Commercial Product Hero (Veo 3 / Veo 3 Fast — Native Audio)

```text
Close-up 85mm macro studio shot of a matte-black ceramic espresso cup resting on travertine stone. Rich golden crema pours smoothly from a stainless steel portafilter in slow motion (60fps feel). Warm morning window side-light casting soft long shadows across the stone grain. Slow 5-degree orbital camera slide from left to right. Native sound: crisp espresso extraction hiss, gentle liquid pour, quiet cafe room tone. No text overlays, no watermarks, no sudden zoom.
```
- **Recommended model**: [Veo 3 / Veo 3 Fast on Vidle](https://vidle.org/models/veo3)
- **Best aspect ratio**: `9:16` (UGC ads / Shorts) or `16:9` (Hero banner)

## 2. E-Commerce UGC Spokesperson (Talking Product Demo)

```text
Handheld 35mm medium close-up of a 30-year-old industrial designer in a sunlit workshop holding a compact aluminum desk lamp. She taps the touch dimmer once; the warm 2700K LED smoothly brightens her face and wooden workbench. Natural eye contact, subtle shoulder movement, soft shallow depth of field (f/2.0). Natural room audio: soft click and calm conversational cadence. Avoid exaggerated facial morphing or extra fingers.
```
- **Pro tip**: Need to keep the exact spokesperson identity across ad variants? Combine with [Vidle AI Image Head Swap](https://vidle.org/tools/image-head-swap) on the opening keyframe before Image-to-Video.

## 3. Multi-Shot Short Drama Character Consistency (Kling / Seedance)

```text
Medium 50mm tracking shot on a rain-slicked Tokyo side street at dusk. A courier wearing a worn olive waxed jacket and yellow canvas crossbody bag walks briskly toward camera, glancing left at a glowing vending machine. Wet asphalt reflects cyan and amber neon. Smooth Steadicam backward tracking at walking pace, consistent focal plane. Subtle rain patter and distant muffled traffic. Keep jacket collar, bag strap, and hairstyle identical throughout the shot.
```
- **Model tradeoff reference**: [Kling vs Seedance Comparison (2026)](https://vidle.org/compare/kling-vs-seedance)

## 4. Seamless 5s → 15s Clip Extension (Continuation Prompt)

```text
Continue seamlessly from the final frame without cutting: maintain identical 35mm warm dusk lighting, olive waxed jacket, and rain reflections. The courier slows to a stop beneath the vending machine awning, reaches into the yellow canvas bag, and pulls out a sealed kraft envelope while rain drips steadily from the metal roof edge. Camera settles into a subtle handheld hold.
```
- **Tool workflow**: [Vidle AI Video Extender](https://vidle.org/tools/video-extend) · [Full Extender Workflow Guide](https://vidle.org/blog/best-ai-video-extender-online-2026)

## 5. Raw Phone Footage → Stylized Commercial B-Roll (Video-to-Video)

```text
Preserve original motion timing and subject silhouette from source clip. Restyle into Kodak Vision3 500T 35mm film aesthetic with subtle halation on highlights, balanced shadow roll-off, natural skin tones, and gentle organic film grain. Do not alter background architecture or subject pose.
```
- **Tool workflow**: [AI Video-to-Video Restyler](https://vidle.org/tools/video-to-video)

## 6. Clean Subject Isolation Without Green Screen

```text
Static 50mm lock-off shot, evenly lit studio key + subtle rim light separating hair and shoulders from a neutral matte gray backdrop. Subject turns 30 degrees and points right for motion-graphics callout placement. Crisp edge contrast, zero motion blur on hands.
```
- **Post-step**: Run through [AI Video Background Remover](https://vidle.org/tools/video-remove-background) for transparent compositing.

---

## Pre-Flight Cost Check

Before committing to a monthly resetting subscription vs non-expiring credit packs, run the included unit-economics calculator:

```bash
python3 tools/per_clip_unit_economics.py --clips 15 40 120
```
