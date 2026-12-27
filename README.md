# Kinetra

Fiziksel olarak tutarlı, etkileşimli video world model'i üzerine araştırma ve uygulama deposu.
Çıkış noktası: [ABot-World-0.5: Reliable Physical Intelligence via Scaling](https://arxiv.org/abs/2612.05986) (Alibaba AMAP CV Lab).

## İçerik

- `docs/kinetra-arastirma.pdf`: makalenin derin dökümü (mimari, eğitim hattı, veri, runtime, sonuçlar, eleştirel okuma) ve uygulama yol haritası
- `kinetra-arastirma.pdf`: raporun ilk sürümü (8 Aralık 2026, 8 sayfa); güncel sürüm `docs/` altındaki
- `scripts/build_pdf.py`: raporu üreten betik (ReportLab + DejaVu)
- `third_party/ABot-World/`: resmi deponun yerel klonu (git'e girmez, aşağıdaki komutla alınır)

## Ne açık?

8 Aralık 2026'da klonlanan depoya göre (commit `ad97aac`):

- Açık (Apache-2.0): inference kodu, Gradio demo, **Iris** (v0.5 causal student, 5B), **Iris-BiT** (bidirectional teacher), FantasyDecoder ağırlıkları, Explorer-500h ve Explorer-4D veri setleri
- Kapalı: Halo-30B ağırlıkları (yalnızca Reactor üzerinden), eğitim kodu, PhysTracer, RSI ve FantasyEvo
- Çalıştırmak için tek NVIDIA GPU (test kartı RTX 5090), CUDA 12.8 ve Linux gerekiyor. Apple Silicon'da çalışmıyor.

## Yol haritası

| Seviye | Hedef | Durum |
|---|---|---|
| L0 | Iris'i çalıştır, FPS/VRAM/gecikme ölç | başladı: depo klonlandı, GPU bekleniyor |
| L1 | Fizik mini-benchmark + VLM hakem | bekliyor |
| L2 | EventAlign maskesi + LoRA fine-tune, önce/sonra ablation | bekliyor |
| L3 | RSI: açık ağırlıklı veri örnekleme döngüsü | bekliyor |
| L4 | Iris-BiT öğretmeniyle kendi causal student'ını eğit | bekliyor |

Ayrıntılar raporun 9. ve 10. bölümlerinde.

## Kurulum

Python 3 ve [GitHub CLI](https://cli.github.com) yeterli. `.env` gerekmiyor (`.env.example` yalnızca isteğe bağlı font dizinini gösterir).

```bash
gh repo clone metinemredonmez/Kinetra
cd Kinetra
python3 -m venv .venv
.venv/bin/pip install reportlab matplotlib
```

Referans depo (isteğe bağlı, yaklaşık 270 MB; raporun dayandığı commit'e sabitlenir):

```bash
git clone https://github.com/amap-cvlab/ABot-World.git third_party/ABot-World
git -C third_party/ABot-World checkout ad97aac
```

## Raporu yeniden üretmek

```bash
.venv/bin/python scripts/build_pdf.py docs/kinetra-arastirma.pdf
```

Betik DejaVu fontlarını önce `KINETRA_FONT_DIR`'de, sonra Linux sistem dizinlerinde, en son matplotlib paketinde arar.
macOS'ta matplotlib kurmak yeterli.

## GitHub'a girmeyenler

`.gitignore` şunları dışarıda tutar; hepsi yeniden indirilebilir ya da üretilebilir olmalı:
`third_party/` (resmi depo klonu), `checkpoints/`, `*.safetensors`, `*.pt` (model ağırlıkları), `data/` (indirilen veri setleri), `.venv/`, `.env` ve anahtar dosyaları.
Kendi ürettiğin veriyi `data/` altına koyma; GitHub'a gitmez.

## Kaynaklar

- Makale: https://arxiv.org/abs/2612.05986
- Proje sayfası: https://amap-cvlab.github.io/ABot-World/
- Referans kod: https://github.com/amap-cvlab/ABot-World
- Iris: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris
- Iris-BiT: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris-BiT
