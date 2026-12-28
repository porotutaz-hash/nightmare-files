"""Phase 3 de « Le buffet à volonté ». Usage : prompts_images.py MASTER_PROMPT.txt SORTIE.md (verrous lus mot pour mot dans le master prompt)"""
import re, sys, json
src = open(sys.argv[1], encoding="utf-8-sig").read()
lock = lambda n: re.search(rf"^Lock {n}:.*?: [\"“](.+?)[\"”]\s*$", src, re.M).group(1)
L1, L2, L3, L4 = (lock(n) for n in (1, 2, 3, 4))
D = {
 "Gérard": "a stocky man in his late 50s with fair ruddy skin, a bald crown with short grey hair on the sides, a thick grey moustache, heavy eyelids, wearing a beige zip-neck fleece over a brown checked shirt, with a pen in the chest pocket",
 "Sandrine": "a woman in her early 50s with lightly tanned skin, short spiky burgundy-red hair, thin arched eyebrows, large turquoise earrings, wearing a fuchsia blouse under a sleeveless white padded vest",
 "Léa": "a young woman aged 20 with pale skin, long straight ash-brown hair with a centre parting, round thin-framed glasses, wearing an oversized mustard-yellow hoodie",
 "Enzo": "a young man in his mid-20s with olive skin, curly bleached-blond hair, a small silver earring, sleepy green eyes, wearing a sky-blue tracksuit top zipped to the neck",
 "Patrick": "a thin man in his 60s with weathered skin, messy white hair, a three-day beard, wearing a crumpled burgundy cardigan with a paper napkin tucked into the collar"}
ENV = "a plain roadside self-service cafeteria on a Sunday at noon: orange vinyl bench seats, a beige laminate table, brown plastic trays, beige walls, a simple stainless-steel buffet counter in the background, flat texture-mapped surfaces, other tables empty"
NEG = L4+", no text, no captions, no watermark, no extra fingers, no distorted faces, no extra characters, no real brand logos"
H = "blocky mitten-like hands with chunky fused fingers"
# titre, action, [(perso, pose, expression, place)], accessoires, (plan, focale, angle)
S = [
 ("La septième assiette", "The family sits side by side behind the table, facing the camera. A tall wobbly stack of empty white plates stands in front of Sandrine.",
  [("Léa", "sitting, elbows on the table, looking sideways at the stack of plates", "worried", "far left"), ("Gérard", f"sitting upright, cutting a slice of ham with knife and fork, {H}, eyes on his plate", "completely blank and calm", "centre-left"), ("Sandrine", f"half standing, both arms thrown up in the air, {H}", "screaming, mouth wide open, eyebrows raised", "centre-right"), ("Enzo", "leaning back in the seat, looking away at nothing", "relaxed, faint smile", "far right")],
  ["tall stack of seven empty white plates", "plate of ham slices", "brown plastic trays", "water jug"], ("wide shot, front-on", "28mm", "eye level")),
 ("Le carnet", "Gérard writes in a tiny notebook lying next to his plate of ham while Léa leans in to read it. The notebook page shows only blurry unreadable scribbles.",
  [("Léa", "leaning in close, neck stretched toward the notebook", "alarmed, eyebrows up, mouth slightly open", "left"), ("Gérard", f"hunched over a small spiral notebook, holding a pen, {H}", "blank, deeply concentrated", "right")],
  ["small spiral notebook with blurry scribbles", "pen", "plate of ham slices"], ("medium two-shot, front-on", "35mm", "eye level")),
 ("L'homme aux frites", "Seen from behind Léa's shoulder. Léa points across the table toward the buffet, where Patrick sleeps standing up, slumped against the french-fry tray. Gérard glances back with a fork halfway to his mouth, Sandrine twists around in her seat.",
  [("Léa", f"seen from behind, only her shoulder, hair and one arm pointing at the buffet, {H}", "face not visible", "foreground left"), ("Gérard", f"sitting, head slightly turned, fork halfway to his mouth, {H}", "blank, unimpressed", "centre"), ("Sandrine", "twisting around in her seat toward the buffet", "shocked, jaw dropped", "right"), ("Patrick", "asleep standing up, slumped against the buffet counter", "eyes closed, peaceful", "small, in the background centre")],
  ["metal tray of french fries", "stainless-steel buffet counter", "fork"], ("over-the-shoulder shot", "32mm", "eye level")),
 ("Patrick", "Patrick sleeps standing up behind the nearly empty french-fry tray, holding metal serving tongs upright like a sceptre.",
  [("Patrick", f"standing asleep, head tilted to one side, metal tongs held upright, {H}", "eyes closed, total peace", "centre")],
  ["metal serving tongs", "nearly empty metal french-fry tray", "warm heat lamp"], ("medium close-up, front-on", "40mm", "eye level")),
 ("L'air marin", "Sandrine grips the edge of the table, turned toward Enzo, who gazes far away as if looking at the ocean. A plate of breaded fish sticks lies between them.",
  [("Sandrine", f"gripping the table edge, leaning toward Enzo, {H}", "desperate, pleading, eyes wide", "left"), ("Enzo", "chin raised, breathing in slowly, looking far off to the right", "dreamy, eyes half closed", "right")],
  ["plate of breaded fish sticks", "small bowl of white sauce"], ("medium two-shot, front-on", "35mm", "eye level")),
 ("Les règles", "Gérard faces the camera and raises one single finger to announce a rule, a fork held upright in his other hand.",
  [("Gérard", f"sitting very straight, one chunky finger raised at chest height, fork upright in the other hand, {H}", "solemn, stone-faced", "centre")],
  ["fork", "plate of ham slices", "brown plastic tray"], ("medium close-up, front-on", "40mm", "eye level")),
 ("Le pain", "The family sits side by side behind the table, facing the camera. Léa points at Enzo, who sits behind a huge mountain of small bread rolls and nothing else.",
  [("Léa", f"leaning forward, arm stretched across, pointing toward Enzo, {H}", "accusing, mouth open", "far left"), ("Gérard", "sitting still, looking at Enzo", "calm, almost moved", "centre-left"), ("Sandrine", "turned toward Gérard, palms up", "betrayed, furious", "centre-right"), ("Enzo", f"holding one bread roll delicately with both hands, bowing his head to it, {H}", "respectful, serene", "far right")],
  ["huge pile of small bread rolls", "brown plastic trays"], ("medium shot, front-on", "32mm", "eye level")),
 ("L'île flottante", "Gérard shields a glass dessert bowl with his forearm: a white meringue island floating on yellow custard. Sandrine reaches toward it with a spoon.",
  [("Gérard", f"one forearm curled around the dessert bowl, body turned to protect it, {H}", "icy, heavy-lidded stare at Sandrine", "left"), ("Sandrine", f"leaning in, arm extended with a spoon toward the bowl, {H}", "bossy, determined, narrowed eyes", "right")],
  ["glass bowl with white meringue floating on yellow custard", "spoon"], ("medium two-shot, front-on", "35mm", "eye level")),
 ("La trahison", "Sandrine sits frozen between the two men with her spoon in the air. Enzo leans in from the right, looking at the dessert bowl in front of Gérard. Gérard looks at Enzo, one hand already on the bowl.",
  [("Gérard", f"sitting, one hand on the dessert bowl, turned toward Enzo, {H}", "blank face with suddenly soft eyes", "left"), ("Sandrine", f"frozen, spoon held in mid-air, {H}", "stunned, mouth open", "centre"), ("Enzo", "leaning in politely toward the bowl", "relaxed, innocent", "right")],
  ["glass bowl with white meringue floating on yellow custard", "spoon"], ("medium shot, front-on", "32mm", "eye level")),
 ("Le buffet ne juge pas", "Enzo faces the camera, holding the dessert bowl in one hand and a spoon in the other. Far behind him, Patrick sleeps standing up against the buffet counter.",
  [("Enzo", f"facing the camera, holding the glass dessert bowl at chest height and a spoon, {H}", "wise, serene, gentle half-smile", "centre foreground"), ("Patrick", "asleep standing up against the buffet counter", "eyes closed, peaceful", "small, in the background left")],
  ["glass bowl with white meringue floating on yellow custard", "spoon", "stainless-steel buffet counter"], ("medium close-up, front-on", "40mm", "eye level")),
]
def bloc(num, titre, action, persos, props, cam, env=ENV, task="text-to-image, first frame for image-to-video, with uploaded style reference image"):
    who = " ".join(f"{n} is {D[n]}; {n} is at the {p.replace('small, in the ', '')} of the frame, {pose}, expression: {ex}." for n, pose, ex, p in persos)
    return json.dumps({"scene_number": num, "scene_title": titre, "model": "Google Gemini Nano Banana", "task": task, "aspect_ratio": "4:3",
        "prompt": f"{L1} {L2} {action} {who} Setting, described as a simple low-detail 3D environment: {env}. Only the listed characters are visible.",
        "characters": [{"name": n, "descriptor": D[n], "pose": pose, "expression": ex, "position_in_frame": p} for n, pose, ex, p in persos],
        "environment": env, "props": props, "camera": {"shot": cam[0], "lens": cam[1]+" feel", "angle": cam[2], "depth_of_field": "deep focus, everything equally soft"},
        "lighting": "flat, even midday interior light, simple soft shadows, no dramatic rim light", "color_grade": "warm beige interior, slightly washed-out hazy colors, one strong clothing accent colour per character",
        "style": L3, "negative": NEG}, ensure_ascii=False, indent=2)
o = ["# Le buffet à volonté : prompts d'image (phase 3)", "", "Ce sont des prompts seulement, aucune image n'est générée. Avec **chaque** prompt, joins l'image de référence de style. Règle le format sur 4:3 ou paysage si l'application le permet.", "", "## Étape 0 : une fiche par personnage", "", "À générer en premier. Garde la meilleure image de chacun.", ""]
for k, n in enumerate(D):
    o += [f"### Personnage {k+1}: {n}", "", "```json", bloc(0, f"Fiche {n}", f"{n} stands alone, facing the camera, arms relaxed.", [(n, f"standing straight, arms relaxed, {H}", "neutral", "centre")], [], ("medium shot, front-on", "35mm", "eye level"), "a plain beige cafeteria wall, simple flat texture-mapped surface", "text-to-image, character reference frame, with uploaded style reference image"), "```", ""]
o += ["## Étape 1 : les 10 scènes", "", "Joins l'image de style **et** les fiches des personnages présents, puis ajoute à la fin du prompt : `Match the rendering style of image 1 and the exact same characters and outfits as the other images.`", ""]
for k, (t, *r) in enumerate(S, 1): o += [f"### Scene {k}: {t}", "", "```json", bloc(k, t, *r), "```", ""]
o += ["## Si le rendu n'est pas bon", "",
 "- **Dessin ou contours :** renvoie l'image de style, remets la phrase « ONE single horizontal 4:3 frame… » tout au début et ajoute `3D polygon render, no outlines`.",
 "- **Plusieurs cases ou image verticale :** force le 4:3 ou le paysage et commence par `ONE single frame`.",
 "- **Trop propre ou trop moderne :** demande une retouche avec le texte ci-dessous, puis applique le filtre.",
 "- **Mains trop réalistes :** répète `blocky mitten-like hands with chunky fused fingers` dans la pose.",
 "- **Visage qui change :** renvoie la meilleure image précédente du personnage.", "", "```text", re.search(r"say: [\"“](Re-render.+?)[\"”]\s*$", src, re.M).group(1), "```", "",
 "## Filtre rétro (à faire sur chaque image avant de l'animer)", "", "```bash", re.search(r"(ffmpeg -i input\.png.+?output\.jpg)", src).group(1), "```", ""]
md = "\n".join(o); open(sys.argv[2], "w", encoding="utf-8").write(md)
B = [json.loads(b) for b in re.findall(r"```json\n(.+?)\n```", md, re.S)]
assert len(B) == 15 and all(b["prompt"].startswith(L1+" "+L2) and b["style"] == L3 and b["negative"].startswith(L4) and all(c["descriptor"] == D[c["name"]] and c["descriptor"] in b["prompt"] for c in b["characters"]) for b in B)
print(len(B), "blocs JSON valides, verrous et descriptions identiques partout"); print(L1[:60], "|", L2[-60:], "|", L3[-50:], "|", L4[-40:])
