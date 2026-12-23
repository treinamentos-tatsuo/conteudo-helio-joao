# J541 — Intro de drone + vídeo da casa (Vl. Damha I)

- Pedido do João em 23/12/2026: uma cena antes do vídeo original (instagram.com/p/DhI9Nm0l5l9, baixado em Downloads/instagram_DhI9Nm0l5l9.mp4), com filmagem de drone vindo até a frente do homem; o drone para e o vídeo original começa.
- Como foi feito: o quadro 0 do vídeo foi expandido duas vezes por IA (gpt-image-2, image-edit), cada nível mais aberto, mantendo o centro no lugar. As camadas foram alinhadas por SIFT (erro abaixo de 1 px) e tiveram a cor igualada à do quadro real. O voo é uma aproximação contínua de 4 s, com leve inclinação e balanço de drone, freando até parar exatamente no quadro 0 real; 0,25 s parado e entra o vídeo original, sem emenda.
- Som: vento grave (ruído filtrado) no voo, sumindo na chegada; depois o áudio original.
- Saída: 1080x1920, 30 fps, 1min42s (`motion/J541_drone-intro-casa-damha-v1.mp4`; fora do git por tamanho, está no POSTS). O original é 720x1280 e foi ampliado.
- Scripts: `motion/_scripts/alinha.py` (alinhamento), `motion/_scripts/voo.py` (voo), `motion/_scripts/edit.sh` (expansão por IA).
