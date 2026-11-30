# hoolo-social

Openbare beelden voor de Instagram-/TikTok-posts van Hoolo, ingepland via Buffer.

- `template.html` + `render.py`: postsjabloon in de Hoolo-huisstijl (Nunito, #0E121C, mint #B3FA7A, paars #A88FFF, honingraat).
- `week*.json`: per post de ontwerptekst, caption en publicatietijd.
- `posts/`: de gerenderde beelden (1080×1350). Buffer haalt ze op via raw.githubusercontent.com.

Render: `python3 render.py week1-2.json`

Reels: `reel.html` (animatie met `render(t)`) + `render_reel.py`, output in `reels/` (1080×1920, 30 fps, H.264).
Render: `python3 render_reel.py reel.html reels/<id>.mp4 10` (voeg `2.0,5.0,9.0` toe voor alleen previewframes).
