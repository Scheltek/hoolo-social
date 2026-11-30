# hoolo-social

Openbare beelden voor de Instagram-/TikTok-posts van Hoolo, ingepland via Buffer.

- `template.html` + `render.py`: postsjabloon in de Hoolo-huisstijl (Nunito, #0E121C, mint #B3FA7A, paars #A88FFF, honingraat).
- `week*.json`: per post de ontwerptekst, caption en publicatietijd.
- `posts/`: de gerenderde beelden (1080×1350). Buffer haalt ze op via raw.githubusercontent.com.

Render: `python3 render.py week1-2.json`
