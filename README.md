# Kinetra

Fiziksel olarak tutarlı, etkileşimli video world model'i üzerine araştırma ve uygulama deposu.
Çıkış noktası: [ABot-World-0.5: Reliable Physical Intelligence via Scaling](https://arxiv.org/abs/2612.05986) (Alibaba AMAP CV Lab).

## İçerik

- `docs/kinetra-arastirma.pdf`: makalenin derin dökümü (mimari, eğitim hattı, veri, runtime, sonuçlar, eleştirel okuma) ve uygulama yol haritası
- `scripts/build_pdf.py`: raporu üreten betik (ReportLab + DejaVu)

## Yol haritası

| Seviye | Hedef | Durum |
|---|---|---|
| L0 | Açık 5B modeli çalıştır, FPS/VRAM/gecikme ölç | bekliyor |
| L1 | Fizik mini-benchmark + VLM hakem | bekliyor |
| L2 | EventAlign maskesi + LoRA fine-tune, önce/sonra ablation | bekliyor |
| L3 | RSI: açık ağırlıklı veri örnekleme döngüsü | bekliyor |
| L4 | Wan2.2 TI2V-5B'den kendi causal student'ını eğit | bekliyor |

Ayrıntılar raporun 10. bölümünde.

## Raporu yeniden üretmek

```bash
pip install reportlab
python3 scripts/build_pdf.py docs/kinetra-arastirma.pdf
```

## Kaynaklar

- Makale: https://arxiv.org/abs/2612.05986
- Proje sayfası: https://amap-cvlab.github.io/ABot-World/
- Referans kod ve ağırlıklar: https://github.com/amap-cvlab/ABot-World
