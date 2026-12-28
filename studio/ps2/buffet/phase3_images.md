# Le buffet à volonté : prompts d'image (phase 3)

Ce sont des prompts seulement, aucune image n'est générée. Avec **chaque** prompt, joins l'image de référence de style. Règle le format sur 4:3 ou paysage si l'application le permet.

## Étape 0 : une fiche par personnage

À générer en premier. Garde la meilleure image de chacun.

### Personnage 1: Gérard

```json
{
  "scene_number": 0,
  "scene_title": "Fiche Gérard",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, character reference frame, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Gérard stands alone, facing the camera, arms relaxed. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the centre of the frame, standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers, expression: neutral. Setting, described as a simple low-detail 3D environment: a plain beige cafeteria wall, simple flat texture-mapped surface. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers",
      "expression": "neutral",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain beige cafeteria wall, simple flat texture-mapped surface",
  "props": [],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Personnage 2: Sandrine

```json
{
  "scene_number": 0,
  "scene_title": "Fiche Sandrine",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, character reference frame, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Sandrine stands alone, facing the camera, arms relaxed. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the centre of the frame, standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers, expression: neutral. Setting, described as a simple low-detail 3D environment: a plain beige cafeteria wall, simple flat texture-mapped surface. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers",
      "expression": "neutral",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain beige cafeteria wall, simple flat texture-mapped surface",
  "props": [],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Personnage 3: Léa

```json
{
  "scene_number": 0,
  "scene_title": "Fiche Léa",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, character reference frame, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Léa stands alone, facing the camera, arms relaxed. Léa is a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie; Léa is at the centre of the frame, standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers, expression: neutral. Setting, described as a simple low-detail 3D environment: a plain beige cafeteria wall, simple flat texture-mapped surface. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Léa",
      "descriptor": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
      "pose": "standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers",
      "expression": "neutral",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain beige cafeteria wall, simple flat texture-mapped surface",
  "props": [],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Personnage 4: Enzo

```json
{
  "scene_number": 0,
  "scene_title": "Fiche Enzo",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, character reference frame, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Enzo stands alone, facing the camera, arms relaxed. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the centre of the frame, standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers, expression: neutral. Setting, described as a simple low-detail 3D environment: a plain beige cafeteria wall, simple flat texture-mapped surface. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers",
      "expression": "neutral",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain beige cafeteria wall, simple flat texture-mapped surface",
  "props": [],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Personnage 5: Patrick

```json
{
  "scene_number": 0,
  "scene_title": "Fiche Patrick",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, character reference frame, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Patrick stands alone, facing the camera, arms relaxed. Patrick is a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar; Patrick is at the centre of the frame, standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers, expression: neutral. Setting, described as a simple low-detail 3D environment: a plain beige cafeteria wall, simple flat texture-mapped surface. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Patrick",
      "descriptor": "a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar",
      "pose": "standing straight, arms relaxed, blocky mitten-like hands with chunky fused fingers",
      "expression": "neutral",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain beige cafeteria wall, simple flat texture-mapped surface",
  "props": [],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

## Étape 1 : les 10 scènes

Joins l'image de style **et** les fiches des personnages présents, puis ajoute à la fin du prompt : `Match the rendering style of image 1 and the exact same characters and outfits as the other images.`

### Scene 1: La septième assiette

```json
{
  "scene_number": 1,
  "scene_title": "La septième assiette",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. The family sits side by side behind the table, facing the camera. A tall wobbly stack of empty white plates stands in front of Sandrine. Léa is a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie; Léa is at the far left of the frame, sitting, elbows on the table, looking sideways at the stack of plates, expression: worried. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the centre-left of the frame, sitting upright, cutting a slice of ham with knife and fork, blocky mitten-like hands with chunky fused fingers, eyes on his plate, expression: completely blank and calm. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the centre-right of the frame, half standing, both arms thrown up in the air, blocky mitten-like hands with chunky fused fingers, expression: screaming, mouth wide open, eyebrows raised. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the far right of the frame, leaning back in the seat, looking away at nothing, expression: relaxed, faint smile. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Léa",
      "descriptor": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
      "pose": "sitting, elbows on the table, looking sideways at the stack of plates",
      "expression": "worried",
      "position_in_frame": "far left"
    },
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "sitting upright, cutting a slice of ham with knife and fork, blocky mitten-like hands with chunky fused fingers, eyes on his plate",
      "expression": "completely blank and calm",
      "position_in_frame": "centre-left"
    },
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "half standing, both arms thrown up in the air, blocky mitten-like hands with chunky fused fingers",
      "expression": "screaming, mouth wide open, eyebrows raised",
      "position_in_frame": "centre-right"
    },
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "leaning back in the seat, looking away at nothing",
      "expression": "relaxed, faint smile",
      "position_in_frame": "far right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "tall stack of seven empty white plates",
    "plate of ham slices",
    "brown plastic trays",
    "water jug"
  ],
  "camera": {
    "shot": "wide shot, front-on",
    "lens": "28mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 2: Le carnet

```json
{
  "scene_number": 2,
  "scene_title": "Le carnet",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Gérard writes in a tiny notebook lying next to his plate of ham while Léa leans in to read it. The notebook page shows only blurry unreadable scribbles. Léa is a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie; Léa is at the left of the frame, leaning in close, neck stretched toward the notebook, expression: alarmed, eyebrows up, mouth slightly open. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the right of the frame, hunched over a small spiral notebook, holding a pen, blocky mitten-like hands with chunky fused fingers, expression: blank, deeply concentrated. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Léa",
      "descriptor": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
      "pose": "leaning in close, neck stretched toward the notebook",
      "expression": "alarmed, eyebrows up, mouth slightly open",
      "position_in_frame": "left"
    },
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "hunched over a small spiral notebook, holding a pen, blocky mitten-like hands with chunky fused fingers",
      "expression": "blank, deeply concentrated",
      "position_in_frame": "right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "small spiral notebook with blurry scribbles",
    "pen",
    "plate of ham slices"
  ],
  "camera": {
    "shot": "medium two-shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 3: L'homme aux frites

```json
{
  "scene_number": 3,
  "scene_title": "L'homme aux frites",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Seen from behind Léa's shoulder. Léa points across the table toward the buffet, where Patrick sleeps standing up, slumped against the french-fry tray. Gérard glances back with a fork halfway to his mouth, Sandrine twists around in her seat. Léa is a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie; Léa is at the foreground left of the frame, seen from behind, only her shoulder, hair and one arm pointing at the buffet, blocky mitten-like hands with chunky fused fingers, expression: face not visible. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the centre of the frame, sitting, head slightly turned, fork halfway to his mouth, blocky mitten-like hands with chunky fused fingers, expression: blank, unimpressed. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the right of the frame, twisting around in her seat toward the buffet, expression: shocked, jaw dropped. Patrick is a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar; Patrick is at the background centre of the frame, asleep standing up, slumped against the buffet counter, expression: eyes closed, peaceful. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Léa",
      "descriptor": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
      "pose": "seen from behind, only her shoulder, hair and one arm pointing at the buffet, blocky mitten-like hands with chunky fused fingers",
      "expression": "face not visible",
      "position_in_frame": "foreground left"
    },
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "sitting, head slightly turned, fork halfway to his mouth, blocky mitten-like hands with chunky fused fingers",
      "expression": "blank, unimpressed",
      "position_in_frame": "centre"
    },
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "twisting around in her seat toward the buffet",
      "expression": "shocked, jaw dropped",
      "position_in_frame": "right"
    },
    {
      "name": "Patrick",
      "descriptor": "a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar",
      "pose": "asleep standing up, slumped against the buffet counter",
      "expression": "eyes closed, peaceful",
      "position_in_frame": "small, in the background centre"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "metal tray of french fries",
    "stainless-steel buffet counter",
    "fork"
  ],
  "camera": {
    "shot": "over-the-shoulder shot",
    "lens": "32mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 4: Patrick

```json
{
  "scene_number": 4,
  "scene_title": "Patrick",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Patrick sleeps standing up behind the nearly empty french-fry tray, holding metal serving tongs upright like a sceptre. Patrick is a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar; Patrick is at the centre of the frame, standing asleep, head tilted to one side, metal tongs held upright, blocky mitten-like hands with chunky fused fingers, expression: eyes closed, total peace. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Patrick",
      "descriptor": "a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar",
      "pose": "standing asleep, head tilted to one side, metal tongs held upright, blocky mitten-like hands with chunky fused fingers",
      "expression": "eyes closed, total peace",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "metal serving tongs",
    "nearly empty metal french-fry tray",
    "warm heat lamp"
  ],
  "camera": {
    "shot": "medium close-up, front-on",
    "lens": "40mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 5: L'air marin

```json
{
  "scene_number": 5,
  "scene_title": "L'air marin",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Sandrine grips the edge of the table, turned toward Enzo, who gazes far away as if looking at the ocean. A plate of breaded fish sticks lies between them. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the left of the frame, gripping the table edge, leaning toward Enzo, blocky mitten-like hands with chunky fused fingers, expression: desperate, pleading, eyes wide. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the right of the frame, chin raised, breathing in slowly, looking far off to the right, expression: dreamy, eyes half closed. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "gripping the table edge, leaning toward Enzo, blocky mitten-like hands with chunky fused fingers",
      "expression": "desperate, pleading, eyes wide",
      "position_in_frame": "left"
    },
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "chin raised, breathing in slowly, looking far off to the right",
      "expression": "dreamy, eyes half closed",
      "position_in_frame": "right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "plate of breaded fish sticks",
    "small bowl of white sauce"
  ],
  "camera": {
    "shot": "medium two-shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 6: Les règles

```json
{
  "scene_number": 6,
  "scene_title": "Les règles",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Gérard faces the camera and raises one single finger to announce a rule, a fork held upright in his other hand. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the centre of the frame, sitting very straight, one chunky finger raised at chest height, fork upright in the other hand, blocky mitten-like hands with chunky fused fingers, expression: solemn, stone-faced. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "sitting very straight, one chunky finger raised at chest height, fork upright in the other hand, blocky mitten-like hands with chunky fused fingers",
      "expression": "solemn, stone-faced",
      "position_in_frame": "centre"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "fork",
    "plate of ham slices",
    "brown plastic tray"
  ],
  "camera": {
    "shot": "medium close-up, front-on",
    "lens": "40mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 7: Le pain

```json
{
  "scene_number": 7,
  "scene_title": "Le pain",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. The family sits side by side behind the table, facing the camera. Léa points at Enzo, who sits behind a huge mountain of small bread rolls and nothing else. Léa is a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie; Léa is at the far left of the frame, leaning forward, arm stretched across, pointing toward Enzo, blocky mitten-like hands with chunky fused fingers, expression: accusing, mouth open. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the centre-left of the frame, sitting still, looking at Enzo, expression: calm, almost moved. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the centre-right of the frame, turned toward Gérard, palms up, expression: betrayed, furious. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the far right of the frame, holding one bread roll delicately with both hands, bowing his head to it, blocky mitten-like hands with chunky fused fingers, expression: respectful, serene. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Léa",
      "descriptor": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
      "pose": "leaning forward, arm stretched across, pointing toward Enzo, blocky mitten-like hands with chunky fused fingers",
      "expression": "accusing, mouth open",
      "position_in_frame": "far left"
    },
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "sitting still, looking at Enzo",
      "expression": "calm, almost moved",
      "position_in_frame": "centre-left"
    },
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "turned toward Gérard, palms up",
      "expression": "betrayed, furious",
      "position_in_frame": "centre-right"
    },
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "holding one bread roll delicately with both hands, bowing his head to it, blocky mitten-like hands with chunky fused fingers",
      "expression": "respectful, serene",
      "position_in_frame": "far right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "huge pile of small bread rolls",
    "brown plastic trays"
  ],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "32mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 8: L'île flottante

```json
{
  "scene_number": 8,
  "scene_title": "L'île flottante",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Gérard shields a glass dessert bowl with his forearm: a white meringue island floating on yellow custard. Sandrine reaches toward it with a spoon. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the left of the frame, one forearm curled around the dessert bowl, body turned to protect it, blocky mitten-like hands with chunky fused fingers, expression: icy, heavy-lidded stare at Sandrine. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the right of the frame, leaning in, arm extended with a spoon toward the bowl, blocky mitten-like hands with chunky fused fingers, expression: bossy, determined, narrowed eyes. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "one forearm curled around the dessert bowl, body turned to protect it, blocky mitten-like hands with chunky fused fingers",
      "expression": "icy, heavy-lidded stare at Sandrine",
      "position_in_frame": "left"
    },
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "leaning in, arm extended with a spoon toward the bowl, blocky mitten-like hands with chunky fused fingers",
      "expression": "bossy, determined, narrowed eyes",
      "position_in_frame": "right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "glass bowl with white meringue floating on yellow custard",
    "spoon"
  ],
  "camera": {
    "shot": "medium two-shot, front-on",
    "lens": "35mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 9: La trahison

```json
{
  "scene_number": 9,
  "scene_title": "La trahison",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Sandrine sits frozen between the two men with her spoon in the air. Enzo leans in from the right, looking at the dessert bowl in front of Gérard. Gérard looks at Enzo, one hand already on the bowl. Gérard is a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket; Gérard is at the left of the frame, sitting, one hand on the dessert bowl, turned toward Enzo, blocky mitten-like hands with chunky fused fingers, expression: blank face with suddenly soft eyes. Sandrine is a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest; Sandrine is at the centre of the frame, frozen, spoon held in mid-air, blocky mitten-like hands with chunky fused fingers, expression: stunned, mouth open. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the right of the frame, leaning in politely toward the bowl, expression: relaxed, innocent. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Gérard",
      "descriptor": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
      "pose": "sitting, one hand on the dessert bowl, turned toward Enzo, blocky mitten-like hands with chunky fused fingers",
      "expression": "blank face with suddenly soft eyes",
      "position_in_frame": "left"
    },
    {
      "name": "Sandrine",
      "descriptor": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
      "pose": "frozen, spoon held in mid-air, blocky mitten-like hands with chunky fused fingers",
      "expression": "stunned, mouth open",
      "position_in_frame": "centre"
    },
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "leaning in politely toward the bowl",
      "expression": "relaxed, innocent",
      "position_in_frame": "right"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "glass bowl with white meringue floating on yellow custard",
    "spoon"
  ],
  "camera": {
    "shot": "medium shot, front-on",
    "lens": "32mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

### Scene 10: Le buffet ne juge pas

```json
{
  "scene_number": 10,
  "scene_title": "Le buffet ne juge pas",
  "model": "Google Gemini Nano Banana",
  "task": "text-to-image, first frame for image-to-video, with uploaded style reference image",
  "aspect_ratio": "4:3",
  "prompt": "Use the uploaded image ONLY as the rendering-style reference (3D render quality, shading, textures, lighting); do NOT copy its people, faces, car or setting. Create the new characters described below. ONE single horizontal 4:3 frame, a soft, slightly blurry, low-resolution 3D in-engine cutscene screenshot from a 2004 home-console game, captured from an old CRT TV, low-polygon character models with visibly faceted silhouettes and blocky mitten-like hands. Enzo faces the camera, holding the dessert bowl in one hand and a spoon in the other. Far behind him, Patrick sleeps standing up against the buffet counter. Enzo is a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck; Enzo is at the centre foreground of the frame, facing the camera, holding the glass dessert bowl at chest height and a spoon, blocky mitten-like hands with chunky fused fingers, expression: wise, serene, gentle half-smile. Patrick is a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar; Patrick is at the background left of the frame, asleep standing up against the buffet counter, expression: eyes closed, peaceful. Setting, described as a simple low-detail 3D environment: a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty. Only the listed characters are visible.",
  "characters": [
    {
      "name": "Enzo",
      "descriptor": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
      "pose": "facing the camera, holding the glass dessert bowl at chest height and a spoon, blocky mitten-like hands with chunky fused fingers",
      "expression": "wise, serene, gentle half-smile",
      "position_in_frame": "centre foreground"
    },
    {
      "name": "Patrick",
      "descriptor": "a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar",
      "pose": "asleep standing up against the buffet counter",
      "expression": "eyes closed, peaceful",
      "position_in_frame": "small, in the background left"
    }
  ],
  "environment": "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty",
  "props": [
    "glass bowl with white meringue floating on yellow custard",
    "spoon",
    "stainless-steel buffet counter"
  ],
  "camera": {
    "shot": "medium close-up, front-on",
    "lens": "40mm feel",
    "angle": "eye level",
    "depth_of_field": "deep focus, everything equally soft"
  },
  "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light",
  "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
  "style": "soft blurry low-resolution 3D in-engine game screenshot, 2004 home-console era graphics rendered at about 512x448 and upscaled, overall soft bilinear-filtered blur with no crisp edges, low-polygon character models with faceted angular shoulders, jaws and elbows, blocky simplified mitten-like hands with chunky fused fingers, hair made of a few flat textured polygon cards, smeary low-resolution textures on faces, clothes, seats and walls, simple per-vertex lighting with soft shading and slightly waxy skin, slightly washed-out hazy colors with light distance fog, mild jagged aliasing and texture shimmer, faint CRT and video-compression softness, simple low-detail environment with flat texture-mapped surfaces and card-like trees",
  "negative": "not sharp, not crisp, not high resolution, not clean vector look, not a modern mobile game, not modern 3D animation, not smooth high-polygon models, no detailed realistic hands, no clean thin outlines, not 2D, not illustration, not drawing, not comic, not cartoon, not anime, not cel-shaded, no panels, no grid, no split screen, no multiple images, no borders, not photorealistic, no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
}
```

## Si le rendu n'est pas bon

- **Dessin ou contours :** renvoie l'image de style, remets la phrase « ONE single horizontal 4:3 frame… » tout au début et ajoute `3D polygon render, no outlines`.
- **Plusieurs cases ou image verticale :** force le 4:3 ou le paysage et commence par `ONE single frame`.
- **Trop propre ou trop moderne :** demande une retouche avec le texte ci-dessous, puis applique le filtre.
- **Mains trop réalistes :** répète `blocky mitten-like hands with chunky fused fingers` dans la pose.
- **Visage qui change :** renvoie la meilleure image précédente du personnage.

```text
Re-render this exact image, same characters, same pose, same camera, as a soft blurry low-resolution 2004 home-console in-engine cutscene screenshot like the reference: lower polygon count, faceted angular silhouettes, blocky mitten-like hands with fused fingers, smeary low-res textures, washed-out hazy colors, soft CRT blur. Not sharp, not a modern mobile game.
```

## Filtre rétro (à faire sur chaque image avant de l'animer)

```bash
ffmpeg -i input.png -vf "scale=400:-2:flags=area,scale=960:720:flags=bilinear,gblur=sigma=0.8,eq=contrast=0.92:saturation=0.9:brightness=0.02,noise=alls=5:allf=t" output.jpg
```
