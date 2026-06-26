# TASK 2 — The 5 Image Prompts (ready to run)

Each prompt = Subject + Style DNA + Lighting + Negative prompt + Aspect ratio.
Copy a block, paste into your image tool, generate. For Midjourney, the `--ar`
and `--no` flags are included. For DALL·E 3 / Stable Diffusion, use the negative
prompt field separately.

---

## 1) LOGO CONCEPT (1:1)
```
A minimalist abstract logo mark for a tech startup named "NOVA", a geometric
hexagonal emblem suggesting a rising star / data node, brushed metal with a
glowing electric-cyan neon edge and a subtle magenta core. Cyberpunk-corporate
aesthetic: sleek minimal corporate forms fused with neon cyberpunk energy.
Color palette: deep midnight navy (#0A0E27) background, electric cyan (#00E5FF)
and magenta (#FF2D78) neon accents, cool steel-grey. Lighting: low-key with neon
rim light and soft glow. Clean, centered, lots of negative space, sharp focus,
8k, vector-like clarity.
--no clutter, text, gibberish letters, watermark, extra elements, blurry, cartoonish  --ar 1:1
```

## 2) HERO IMAGE (16:9)
```
A cinematic website hero image for tech startup NOVA: a sleek futuristic corporate
office at night blending into a neon cyberpunk skyline through floor-to-ceiling
glass; a single confident professional silhouette viewed from behind looking at a
holographic data dashboard. Cyberpunk-corporate aesthetic, deep midnight navy and
charcoal, electric-cyan and magenta neon accents, brushed metal and dark glass,
holographic reflections. Lighting: moody low-key, volumetric neon glow, soft rim
light. Wide cinematic composition, ample negative space on the right for headline
text, sharp focus, 8k, highly detailed.
--no clutter, text artifacts, distorted faces, extra fingers, watermark, blurry, oversaturated rainbow  --ar 16:9
```

## 3) ICON — CLOUD / DATA (1:1)
```
A single feature icon: a stylized cloud merged with a circuit-node pattern,
glowing electric-cyan outline on a deep midnight-navy rounded-square tile,
brushed-metal bevel, soft neon glow. Cyberpunk-corporate aesthetic, consistent
with a premium tech brand. Lighting: low-key with cyan rim light. Centered,
minimal, crisp, 8k.
--no clutter, text, gibberish, watermark, blurry, cartoonish, busy background  --ar 1:1
```

## 4) ICON — SECURITY / SHIELD (1:1)
```
A single feature icon: a sleek geometric shield with a keyhole/lock motif,
glowing magenta-and-cyan neon outline on a deep midnight-navy rounded-square tile,
brushed-metal bevel, holographic sheen. Cyberpunk-corporate aesthetic, matching
the cloud icon's style exactly for a consistent set. Lighting: low-key neon rim
light. Centered, minimal, crisp, 8k.
--no clutter, text, gibberish, watermark, blurry, cartoonish, busy background  --ar 1:1
```

## 5) ICON — SPEED / BOLT (1:1)
```
A single feature icon: a stylized lightning bolt inside a hexagon, glowing
electric-cyan with a magenta spark, on a deep midnight-navy rounded-square tile,
brushed-metal bevel, soft volumetric glow. Cyberpunk-corporate aesthetic, matching
the cloud and shield icons exactly so the three read as one set. Lighting: low-key
neon rim light. Centered, minimal, crisp, 8k.
--no clutter, text, gibberish, watermark, blurry, cartoonish, busy background  --ar 1:1
```

---

## IMAGE-TO-IMAGE CONSISTENCY (the required step)
Goal: keep the **same character/object** across different scenes.

**Method A — Midjourney:** Generate the hero image. Copy its image URL. In a new
prompt, paste the URL at the front, then describe a NEW scene (e.g., "same
professional, now in a neon boardroom presenting to a holographic team"). Add
`--cref <url>` (character reference) to lock the character.

**Method B — DALL·E 3 / ChatGPT:** Upload your generated character image and say:
"Keep this exact character and style. Place them in a new scene: [describe]."

**Method C — Stable Diffusion:** Use img2img. Load your base image, set denoising
strength 0.4–0.6, keep the same Style DNA + negative prompt, change only the scene
description.

**Deliverable for this sub-task:** the same NOVA character/mascot shown in 2
different scenes that clearly look like the same subject. Save both + the prompts.

---

## WHAT YOU MUST DO ON YOUR PC
- Generating the actual image files requires your Midjourney/DALL·E/SD account — I
  can't render them here. Run the 5 prompts, download the images, and save them
  in this folder as `1_logo.png`, `2_hero.png`, `3_icon_cloud.png`, etc.
- Keep this `image_prompts.md` next to them so the prompts are documented (that's
  graded).
