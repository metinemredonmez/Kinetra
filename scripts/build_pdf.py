# -*- coding: utf-8 -*-
"""Kinetra arastirma raporunu uretir: python3 scripts/build_pdf.py [cikti.pdf]

DejaVu fontlari su sirayla aranir: KINETRA_FONT_DIR, Linux sistem dizinleri,
kuruluysa matplotlib'in paketledigi fontlar (macOS icin: pip install matplotlib).
"""
import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Preformatted, KeepTogether)

def font_dir():
    dirs = [os.environ.get("KINETRA_FONT_DIR", ""), "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu"]
    try:
        import matplotlib
        dirs.append(os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf"))
    except ImportError:
        pass
    for d in dirs:
        if d and os.path.isfile(os.path.join(d, "DejaVuSans.ttf")):
            return d
    sys.exit("DejaVu fontları bulunamadı: KINETRA_FONT_DIR ayarla ya da 'pip install matplotlib' kur.")

FD = font_dir()
pdfmetrics.registerFont(TTFont("DV", os.path.join(FD, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVB", os.path.join(FD, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVI", os.path.join(FD, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVM", os.path.join(FD, "DejaVuSansMono.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVB")

INK = colors.HexColor("#14213D"); ACC = colors.HexColor("#0B7A75"); MUT = colors.HexColor("#5C677D")
BG = colors.HexColor("#F3F6F9"); WARN = colors.HexColor("#9A3412"); LINE = colors.HexColor("#CBD5E1")

S = {
 "title": ParagraphStyle("title", fontName="DVB", fontSize=26, leading=32, textColor=INK),
 "sub": ParagraphStyle("sub", fontName="DV", fontSize=12, leading=17, textColor=MUT),
 "h1": ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=20, textColor=INK, spaceBefore=14, spaceAfter=6, keepWithNext=1),
 "h2": ParagraphStyle("h2", fontName="DVB", fontSize=11, leading=15, textColor=ACC, spaceBefore=9, spaceAfter=3, keepWithNext=1),
 "p": ParagraphStyle("p", fontName="DV", fontSize=9.5, leading=14, textColor=colors.black, spaceAfter=5, alignment=TA_LEFT),
 "b": ParagraphStyle("b", fontName="DV", fontSize=9.5, leading=13.5, leftIndent=12, bulletIndent=2, spaceAfter=2),
 "note": ParagraphStyle("note", fontName="DVI", fontSize=8.5, leading=12, textColor=WARN, spaceAfter=5),
 "cell": ParagraphStyle("cell", fontName="DV", fontSize=8.3, leading=11),
 "cellb": ParagraphStyle("cellb", fontName="DVB", fontSize=8.3, leading=11, textColor=colors.white),
 "code": ParagraphStyle("code", fontName="DVM", fontSize=8, leading=11, backColor=BG, borderPadding=6, leftIndent=4, spaceAfter=8, spaceBefore=4),
}
story = []
def H1(t): story.append(Paragraph(t, S["h1"]))
def H2(t): story.append(Paragraph(t, S["h2"]))
def P(t): story.append(Paragraph(t, S["p"]))
def N(t): story.append(Paragraph(t, S["note"]))
def B(items):
    for i in items: story.append(Paragraph(i, S["b"], bulletText="•"))
    story.append(Spacer(1, 3))
def CODE(t): story.append(Preformatted(t, S["code"]))
def T(rows, widths, hl=None):
    data = [[Paragraph(str(c), S["cellb"] if r == 0 else S["cell"]) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), INK), ("GRID", (0, 0), (-1, -1), 0.4, LINE),
          ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG]),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if hl is not None: st.append(("BACKGROUND", (0, hl), (-1, hl), colors.HexColor("#D5F0EC")))
    t.setStyle(TableStyle(st)); story.append(t); story.append(Spacer(1, 8))

# ---------- Kapak ----------
story += [Spacer(1, 50 * mm), Paragraph("Kinetra", S["title"]), Spacer(1, 4 * mm),
          Paragraph("ABot-World-0.5 derin araştırma ve uygulama yol haritası", S["sub"]), Spacer(1, 3 * mm),
          Paragraph("Fiziksel olarak tutarlı, etkileşimli video world model'i: nasıl çalışıyor, ne kadarı açık, tek kişi neresinden başlar", S["sub"]),
          Spacer(1, 60 * mm),
          Paragraph("Kaynak makale: ABot-World-0.5: Reliable Physical Intelligence via Scaling (arXiv:2612.05986, Alibaba AMAP CV Lab)", S["sub"]),
          Paragraph("Hazırlanma tarihi: 8 Aralık 2026 · Emre için", S["sub"]),
          Paragraph("Güncelleme: 8 Aralık 2026 · resmi depo kontrolü (amap-cvlab/ABot-World, commit ad97aac)", S["sub"]), PageBreak()]

# ---------- 1 ----------
H1("1. Kısa özet")
P("ABot-World-0.5, kullanıcının hareket, kamera ve metin komutlarına anlık tepki veren video üreten bir <b>etkileşimli world model</b>. "
  "Makalenin iddiası şu: bu sınıftaki modellerde asıl darboğaz görüntü kalitesi değil, <b>fiziksel sonucun güvenilirliği</b>. "
  "Yani top duvara çarpınca sekmeli, karakter çamura girince iz bırakmalı, sahneden çıkıp dönünce nesne yerinde durmalı.")
B(["<b>İki model:</b> Iris-5B (aksiyon koşullu video, Wan2.2 TI2V-5B tabanlı) ve Halo-30B (video + sesi tek transformer'da birlikte üreten büyük model).",
   "<b>Ana bulgu:</b> veri 150K'dan 1.2M örneğe çıkınca fizik skoru iki modelde de iki katından fazla artıyor. Lokal temas (çarpışma, yüzey) veriyle çözülüyor; çok ajanlı tepki ve uzun süreli hafıza ise model kapasitesi istiyor.",
   "<b>Hız:</b> Halo tek B200'de 480p/24 FPS, dört B200'de 720p/24 FPS. Iris tek RTX 5090'da 1280×704'te 17-21 FPS.",
   "<b>Açıklık:</b> 24 Kasım 2026'dan beri v0.5'in 5B öğrenci modeli <b>Iris</b>, çift yönlü öğretmeni <b>Iris-BiT</b>, FantasyDecoder ağırlıkları, inference kodu ve 500 saatlik veri seti Apache-2.0 ile açık. "
   "Halo-30B yalnızca barındırılan erişimle (Reactor) kullanılabiliyor; eğitim kodu yayınlanmamış.",
   "<b>Senin için anlamı:</b> sıfırdan eğitmek bireysel ölçekte gerçekçi değil; ama açık Iris'i çalıştırıp üstüne aksiyon adaptörü, olay hizalama ve kendi değerlendirme hattını kurmak tek kişiyle yapılabilir. "
   "Öğretmen modelin de açık olması, damıtma denemelerinde en pahalı adımı (öğretmeni eğitmek) atlamanı sağlar. Bölüm 10 bunun planı."])
N("Okuma kapsamı: arXiv özeti, PDF'in tamamı (otomatik çıkarım üzerinden), proje sayfası ve GitHub deposu. PDF'i bir özetleyici model aracılığıyla okudum; "
  "aşağıda 'makalede yok' dediğim yerler o çıkarımda bulunmayan bilgilerdir, sayfa sayfa elle doğrulanmadı. "
  "Bölüm 9 ve 10 ile 'Depo:' diye başlayan notlar, 8 Aralık 2026'da klonlanan resmi depoya göre güncellendi.")

# ---------- 2 ----------
H1("2. Sistem: Iris ve Halo")
T([["", "Iris-5B", "Halo-30B"],
   ["Çıktı", "Yalnızca video", "Video + senkron ses"],
   ["Taban", "Wan2.2 TI2V-5B üzerine kurulu", "Iris tasarımının büyütülmüş DiT'i; tek ortak transformer"],
   ["Modaliteler", "Video latent", "Video ve ses latent'leri ortak attention, ayrı çıkış başlıkları (her biri kendi flow hızını tahmin eder)"],
   ["Kontrol", "Framewise aksiyon (WASD/kamera) + metin olayları", "Aynısı + temel hareket için ayrı bir framewise yol"],
   ["Gerçek zaman", "RTX 5090, 1280×704, 17-21 FPS", "1×B200: 480p/24 FPS · 4×B200: 720p/24 FPS"],
   ["Güçlü olduğu", "Çarpışma, yüzey etkileşimi", "Ek olarak çok ajanlı temas ve uzun süreli hafıza"]], [28, 62, 80])
P("Wan2.2 TI2V-5B hakkında bilinmesi gereken: 16×16×4 sıkıştırma oranlı bir VAE kullanıyor ve 720p/24 FPS üretimi RTX 4090 sınıfı tek tüketici kartında çalışabiliyor. "
  "Iris'in tek 5090'da gerçek zamana yaklaşabilmesinin temel nedeni bu yüksek sıkıştırmalı latent uzayı.")

# ---------- 3 ----------
H1("3. Mimari detay")
H2("3.1 Latent ve chunk yapısı")
B(["Video ve ses için <b>ayrı VAE</b>'ler var.",
   "Üretim birimi <b>causal chunk</b>: 3 video latent frame + aynı zaman aralığına düşen ses latent'leri (C = 3).",
   "Chunk içinde attention çift yönlü, chunk'lar arasında nedensel (yalnızca geçmişe bakar).",
   "Geçmiş, sınırlı bir <b>KV cache</b>'te tutuluyor: kapasite 21 latent frame; eski chunk'lar atılıyor."])
N("Makalede yok: katman sayısı, hidden boyut, head sayısı, VAE sıkıştırma oranları (Halo için), parametre dağılımı.")
N("Depo (configs/iris/long_forcing_dmd.yaml): Iris'te chunk başına 3 latent frame, local_attn_size 21, 48 kanallı latent, 1280×704 için 44×80 latent ızgara. "
  "KV penceresi 21 × 22 × 40 = 18.480 video token'ı, üstüne 5 referans görüntüsünün (head, front, left, right, back) token'ları.")
H2("3.2 Aksiyon koşullama")
P("Bir aksiyon encoder'ı frame bazlı kontrolleri zaman sıralı özelliklere çeviriyor. Her DiT bloğunda <b>aksiyon koşullu AdaLN dalı</b> bu özellikleri scale/shift değerlerine eşliyor "
  "ve attention'dan önce normalize edilmiş video özelliklerini modüle ediyor. Cross-attention ile değil, normalizasyon üzerinden enjeksiyon: ucuz ve frame hizalı.")
P("İnternet videosunda aksiyon etiketi olmadığı için her shot'ta 6-DoF kamera yörüngesi tahmin ediliyor; ardışık frame'ler arası göreli poz değişimi eşiklenerek <b>sözde kamera-aksiyon etiketleri</b> türetiliyor.")
H2("3.3 EventAlign: olayları zamana bağlama")
P("Sorun: tek bir global prompt 'top duvara çarpıyor, sonra kutu devriliyor' dediğinde model hangi olayın ne zaman olacağını karıştırır. "
  "Çözüm: global sahne tanımı ve her <b>lokal olay prompt'u</b> ayrı encode edilir, token aralıkları saklanır; her latent yalnızca kendi zaman aralığındaki olayın prompt'unu görebilir.")
CODE("Atama (Denk. 3):   k(i) = argmax_k |I_i ∩ E_k|   (örtüşme > 0 ise),  aksi halde  k(i) = ∅\n"
     "Maske (Denk. 4):   M_ij = 0     eğer token j ∈ P_k(i)\n"
     "                   M_ij = −∞    aksi halde;   k(i) = ∅ ise tüm lokal prompt'lar kapalı\n"
     "I_i: latent i'nin zaman aralığı · E_k: olay k'nın aralığı · P_k: olay k'nın prompt token'ları")
B(["Kural video ve ses latent'lerine ayrı ayrı uygulanır; sınırdaki latent en çok örtüştüğü olaya gider.",
   "Global prompt, görsel referanslar ve ortak medya bağlamı tüm token'lara açık kalır.",
   "Uygulaması basit: cross-attention'a eklenen additive bir maske. Mimariyi değiştirmeden fine-tune ile eklenebilir."])
N("Depo: bu fikrin demodaki karşılığı 'Skill' düğmesi; lokal olay prompt'unu dört üretim chunk'ı boyunca etkinleştiriyor (depo bunu TAEC diye adlandırıyor). "
  "Iris-BiT'in prompt JSON'u (mode: chunkwise; frame_ranges, global_prompts, action_prompts) olay etiketlerinin veri formatını gösteriyor: L2 için hazır bir şablon.")
H2("3.4 Eğitim hedefi")
CODE("L_AV = L_v + λ_a · L_a\n"
     "L_m  = E[ w_m(t_m) · ‖ û_m − (ε_m − z_0^m) ‖² ] ,   m ∈ {v, a}\n"
     "z_0: temiz latent · ε: gürültü · û: tahmin edilen hız · w_m: timestep ağırlığı")
N("Makalede yok: λ_a değeri, w_m'nin açık formu, optimizer, öğrenme oranı, batch, adım sayısı ve toplam compute bütçesi.")

# ---------- 4 ----------
H1("4. Eğitim hattı: teacher'dan gerçek zamanlı student'a")
T([["Aşama", "Ne yapılıyor", "Neden"],
   ["0 · Bidirectional teacher", "Eşli video+ses üzerinde flow matching; tüm klip üzerinde çift yönlü attention", "En yüksek kalite; ama akış halinde çalışamaz"],
   ["1 · Teacher forcing", "Causal student teacher'dan başlatılır; temiz gerçek geçmiş verilir, hedef chunk'ın video ve sesi ayrı gürültülenir; causal chunk maskesi + EventAlign maskesi", "Nedensel üretimi öğretmek"],
   ["2 · ODE distillation", "Causal model ortak denoising yörüngeleri üretir; az adımlı student ara gürültülü durumdan doğrudan temiz uca gitmeyi öğrenir", "Adım sayısını düşürmek (runtime'da 4 adım)"],
   ["3 · LongForcing", "Student'ın kendi uzun rollout'ları üzerinde distribution-matching distillation; uzun ufuklu teacher gözetiminde", "Exposure bias: model kendi hatalı çıktısı üzerinde devam etmeyi öğrenir"]], [38, 82, 50])
P("Bu zincir literatürdeki bilinen hattın (CausVid → Self-Forcing → Rolling/Causal Forcing) ses eklenmiş ve uzun ufka taşınmış hali. "
  "Self-Forcing'in çekirdek fikri de aynı: eğitimde otoregresif rollout'u KV cache ile açıp modeli kendi ürettiği geçmişe koşullamak ve video düzeyinde bir kayıpla denetlemek.")
N("Makalede yok: Aşama 2'nin tam kayıp fonksiyonu.")
N("Depo: Aşama 0'ın video modeli Iris-BiT olarak açık: tüm klip üzerinde attention, mutlak RoPE, varsayılan 48 FlowMatch adımı ve CFG 3.0. "
  "Öğrenci Iris göreli RoPE ve 4 adım (1000 / 750 / 500 / 250) kullanıyor. Aşama 1-3'ün eğitim kodu yayınlanmamış.")

# ---------- 5 ----------
H1("5. Veri: PhysTracer ve kendini iyileştirme döngüsü")
H2("5.1 PhysTracer")
P("Kaynaklar: gerçek robot kayıtları, internet videosu, simülasyon, sentetik veri ve oyun kayıtları. Kaynak başına büyüklük verilmemiş.")
B(["<b>Klip seçimi:</b> tam nedensel bağlam aranır: başlangıç durumu → aksiyon → tepki → kalıcı sonuç.",
   "<b>Zamansal olay etiketleme:</b> global prompt, olay başlangıç/bitiş aralıkları, lokal prompt'lar, senkron kontrol ve ses. Sınırlar video frame'lerinden, motor log'larından veya simülasyon zaman damgalarından gelir.",
   "<b>Kalite kontrol (4 kontrol):</b> video kullanılabilirliği, içerik geçerliliği, olay-metin tutarlılığı, göreve özel geçerlilik.",
   "<b>Kürasyon:</b> kaynak, kategori ve kalite metadata'sı ile dengeli örnekleme."])
P("<b>On fizik kategorisi:</b> robot manipülasyonu, birinci şahıs gündelik etkileşim, dinamik dünya gözlemi, çarpışma ve temas, yerçekimi ve düşme, karakter hareketi, "
  "doğal ortam etkileşimi, aktif etkileşim, yansıma ve ışık, deformasyon ve yıkım.")
H2("5.2 Fizik güdümlü özyinelemeli iyileştirme (RSI)")
P("Her turda model sabit sahne/kontrol/olay koşullarında rollout üretir; bir değerlendirme ajanı örneklenen frame'leri beş boyutta puanlar. "
  "'İstenen aksiyon hiç yapılmadı' ile 'aksiyon yapıldı ama fiziksel sonucu yanlış' ayrı tutulur. Zayıf gruplar için ajan mevcut korpustan eşleşen klipleri çeker, gerekirse yeni oyun kaydı/internet videosu toplar.")
CODE("Açık:        e_t(g) = 1 − s_t(g)\n"
     "Ağırlık:     π_t(g) = exp(e_t(g)/τ_t) / Σ_h exp(e_t(h)/τ_t)\n"
     "Karışım:     P_t = (1 − λ_t)·P_base + λ_t · Σ_g π_t(g) · Uniform(D_t,g)\n"
     "Kazanç:      Δ_t(g) = s_{t+1}(g) − s_t(g)\n"
     "Ajan:        A_{t+1} = Revise(A_t, H_{t+1})   (yalnızca doğrulama skoru artar ve ciddi gerileme yoksa kabul)")
P("Özü: zayıf olduğun fizik türünden daha çok örnek çek, softmax sıcaklığı ile ne kadar agresif olacağını ayarla. Ajanın LLM'i sabit; değişen yalnızca karar kuralları.")
N("Makalede yok: τ ve λ değerleri, kaç RSI turu yapıldığı ve RSI'nin tek başına ne kazandırdığı.")

# ---------- 6 ----------
H1("6. Inference ve runtime")
H2("6.1 FantasyDecoder")
P("Transformer tabanlı akış halinde çalışan decoder. Sıra önemli: <b>önce zamanda upsample</b>, kompakt uzamsal ızgarada spatiotemporal attention ile iyileştirme, <b>en son uzamsal açılım</b>. "
  "Chunk içi çift yönlü, chunk arası nedensel attention; her aşamada bir chunk'lık sınırlı KV cache. Uzamsal açılımı sona bırakmak, her ekseni 8× açan uzam-öncelikli tasarıma göre 64× daha az iyileştirme token'ı ve 4.096× daha düşük karesel attention maliyeti demek.")
T([["Decoder (480p, 21 frame, RTX A6000)", "PSNR ↑", "LPIPS ↓", "Flicker ↓", "FPS ↑", "Bellek (GiB) ↓"],
   ["Wan2.2 causal", "32.68", "0.0582", "0.02252", "8.31", "8.46"],
   ["LightVAE", "28.76", "0.1243", "0.03384", "448.29", "0.255"],
   ["FantasyDecoder", "33.47", "0.0516", "0.01939", "68.63", "1.673"]], [48, 22, 24, 26, 22, 28], hl=3)
P("Okuma: kalite olarak en iyisi, native decoder'dan 8.26× hızlı ve %80.2 daha az bellek. Ama LightVAE hâlâ yaklaşık 6.5× daha hızlı; yani bu bir kalite/hız dengesi, mutlak kazanım değil.")
N("Depo: ölçüm koşulu (RTX A6000, 21 frame) depo README'sinden; README bunların uçtan uca FPS olmadığını da vurguluyor. FantasyDecoder ağırlıkları Iris checkpoint'inin içinde "
  "(FantasyDecoder/model.pt) ve configs/iris/model_inference.yaml ile seçiliyor. Depodaki diğer hızlı decoder TAEW2.2 (taehv); makaledeki LightVAE ile aynı olup olmadığı yazmıyor.")
H2("6.2 Iris runtime (tek RTX 5090, 1280×704, batch 1, 4 adım + clean-KV geçişi)")
T([["Konfigürasyon", "FPS"],
   ["v0 native runtime + LightVAE", "15.60"],
   ["v0.5 optimize runtime + LightVAE", "21.05 (+%34.9)"],
   ["v0.5 + FantasyDecoder (SageAttention2, FP8 linear, ortak giriş kuantizasyonu)", "16.97"]], [130, 40])
B(["Optimizasyonlar: MXFP4 DiT, SageAttention2, ortak QKV giriş kuantizasyonu, chunk'tan bağımsız aksiyon-adaptör özelliklerinin yeniden kullanımı, native RoPE füzyonu, GPU'da uint8 dönüşümü, pinned device-to-host transfer.",
   "<b>Girdi-çıktı gecikmesi raporlanmamış.</b> Yazarlar da FPS'in gecikmeyi yansıtmadığını not ediyor. Etkileşimli bir sistem için asıl metrik bu.",
   "Depoda FPS ölçümü için abot_world/iris/benchmark_cli.py var (kuantizasyon türlerini karşılaştırıyor); tuş-ekran gecikmesini ölçen bir araç yok."])
H2("6.3 FantasyEvo: prompt harness")
P("Kullanıcının ham girdisini modele uygun global prompt + lokal olay prompt'ları + aktif aralıklara çeviren bir ajan katmanı. Harness çevrimdışı evrimleştiriliyor: "
  "değerlendirme ajanı rollout'ları dört açıdan puanlıyor (aksiyonun icrası, fiziksel sonuç, sahne bütünlüğü, görsel sadakat), evrim ajanı hata notlarından genel kural değişiklikleri öneriyor; "
  "değişiklikler ayrı tutulan doğrulama senaryolarında eşleşmiş ilk frame/kontrol/seed ile sınanıp kabul ya da reddediliyor. Canlıda her güncellemede tek ajan geçişi yeterli.")
N("Makalede yok: FantasyEvo'nun sayısal katkısı.")

# ---------- 7 ----------
H1("7. Değerlendirme ve sonuçlar")
H2("7.1 Fizik benchmark'ı")
B(["319 vaka: çarpışma 87, yerçekimi 71, NPC teması 68, yüzey etkileşimi 53, uzun süreli hafıza 40.",
   "8 görsel stil ailesi (gerçekçi 93, anime 56, kâğıt/kil/keçe 39 ...); özneler: insan 213, hayvan 61, robot 22, araç 19, diğer 4.",
   "Puanlama: hakem VLM (Qwen3.8-27B) 3 FPS örneklenen frame'lere genel (T1) ve hedef boyut (T2) için 0-3 verir. Vaka skoru = (T1+T2)/2 × 100/3. Genel skor beş boyutun ağırlıksız ortalaması."])
H2("7.2 Ölçekleme (150K → 1.2M örnek, 8 nokta)")
T([["Model", "1", "2", "3", "4", "5", "6", "7", "8 (1.2M)"],
   ["Iris-5B", "32.43", "39.78", "40.12", "43.92", "53.03", "56.15", "61.54", "68.07"],
   ["Halo-30B", "41.50", "42.89", "44.01", "57.33", "69.37", "73.61", "81.26", "84.32"]], [28, 17, 17, 17, 17, 17, 17, 17, 23])
P("Halo 750K örnekte 69.37 ile Iris'in 1.2M skorunu (68.07) %37.5 daha az veriyle geçiyor. Ara noktaların tam örnek sayıları çıkarımda net değil; seriyi sırasıyla verdim.")
T([["Boyut (1.2M örnekte)", "Iris-5B", "Halo-30B", "Yorum"],
   ["Çarpışma", "92.8", "92.9", "Veri yetiyor"],
   ["Yüzey etkileşimi", "84.8", "86.1", "Veri yetiyor"],
   ["Yerçekimi", "64.2", "73.1", "Kapasite biraz yardım ediyor"],
   ["Uzun süreli hafıza", "69.0", "90.7", "Kapasite gerekiyor"],
   ["NPC teması", "29.6", "78.8", "5B'de tavan; kapasite şart"]], [48, 26, 26, 70], hl=5)
H2("7.3 WBench Navigation (158 vaka, aynı hakem)")
T([["Model", "Ort.", "Kalite", "Sahne", "Etkileşim", "Tutarlılık", "Fizik"],
   ["ABot-World-0.5 Halo", "84.8", "81.1", "88.8", "88.6", "91.4", "74.2"],
   ["Jelly-World", "82.7", "81.2", "79.2", "89.8", "91.8", "71.3"],
   ["VWA-World", "82.4", "82.1", "86.6", "82.5", "89.2", "71.6"],
   ["CausalPDD", "81.8", "81.2", "76.0", "89.2", "88.9", "73.5"],
   ["XGEN-Jing (bidir.)", "81.7", "82.4", "91.0", "75.6", "88.1", "71.5"],
   ["Alaya-EVOKE-Turbo", "80.9", "81.9", "82.1", "83.9", "88.1", "68.7"],
   ["XGEN-Jing (4 adım AR)", "79.7", "81.3", "90.2", "78.7", "83.7", "64.6"]], [50, 18, 20, 20, 22, 22, 18], hl=1)
P("Halo ortalamada birinci ama fark küçük (2.1 puan); kalite, etkileşim ve tutarlılıkta birinci değil. Sıralama yazarların kendi beyanı (1 Aralık 2026 itibarıyla 15 açık girişte ilk sıra).")

# ---------- 8 ----------
H1("8. Eleştirel okuma")
B(["<b>Hakem bir model.</b> Tüm fizik skorları bir VLM'in 3 FPS'lik frame'lere verdiği 0-3 puandan türüyor. Fiziksel ölçüm, gerçek dünya görevi veya sese özel değerlendirme yok. Yazarlar bunu sınırlama olarak kabul ediyor.",
   "<b>Ablation yok.</b> EventAlign, RSI ve FantasyEvo'nun tek tek ne kazandırdığı gösterilmemiş. Kontrollü tek karşılaştırma veri ölçeği ve model ölçeği.",
   "<b>'Ölçek her şeyi çözüyor' iddiası karışık.</b> 5B → 30B geçişinde ses modalitesi de ekleniyor ve taban model değişiyor; kazancın ne kadarının saf parametre sayısından geldiği ayrıştırılmamış.",
   "<b>Gecikme bilinmiyor.</b> 24 FPS akış hızı, tuşa bastıktan kaç ms sonra tepki gördüğünü söylemez.",
   "<b>Kalıcı durum temsili yok.</b> Hafıza 21 latent frame'lik KV cache'e dayanıyor; açık bir dünya durumu tutulmuyor. Uzun oturumlarda sürüklenme beklenir.",
   "<b>Az adım + düşük hassasiyet.</b> 4 adım ve FP8/MXFP4 kuantizasyonun biriken fizik hatasına etkisi henüz ölçülmemiş.",
   "<b>Yeniden üretilebilirlik zayıf.</b> Hiperparametreler, compute bütçesi, RSI tur sayısı ve veri kaynağı dağılımı yok. Ağırlıklar açık ama eğitim kodu, PhysTracer ve RSI hattı yayınlanmadı."])

# ---------- 9 ----------
H1("9. Ne açık, ne kapalı")
T([["Bileşen", "Durum", "Not"],
   ["Inference kodu + Gradio demo", "Açık (Apache-2.0)", "github.com/amap-cvlab/ABot-World · Docker ortam imajı: amapcvlab/abot-world:v0-env"],
   ["Iris (v0.5 causal student, 5B)", "Açık (24 Kasım 2026)", "Hugging Face: acvlab/ABot-World-0-5-5B-Iris · ModelScope'ta da var"],
   ["Iris-BiT (bidirectional teacher)", "Açık (24 Kasım 2026)", "Hugging Face: acvlab/ABot-World-0-5-5B-Iris-BiT · 48 adım, CFG 3.0"],
   ["FantasyDecoder", "Açık", "Iris checkpoint'inin içinde: FantasyDecoder/model.pt"],
   ["ABot-World-0-5B-LF (v0 causal student)", "Açık", "Hugging Face: acvlab/ABot-World-0-5B-LF · v0 README'si"],
   ["Explorer-500h ve Explorer-4D veri setleri", "Açık", "Hugging Face ve ModelScope"],
   ["Halo-30B", "Ağırlıklar kapalı", "Yalnızca barındırılan erişim (Reactor). Iris'in barındırılan sürümü Studio'da (abot-world.amap.com)"],
   ["Eğitim kodu", "Yayınlanmamış", "Depoda optimizer ya da eğitim döngüsü yok; scheduler'da yalnızca training_target / training_weight yardımcıları var"],
   ["PhysTracer, RSI, FantasyEvo, fizik benchmark'ı", "Yayınlanmamış", "Depoda bunlara ait kod yok"]], [58, 34, 78])
H2("9.1 Çalıştırma koşulları (depo README, Docker README ve FAQ)")
B(["<b>Yazılım:</b> Ubuntu 22.04, CUDA 12.8, Python 3.12, PyTorch 2.8.0, FlashAttention 2.8.1, SageAttention. Docker için NVIDIA Container Toolkit; en az 64 GB sistem RAM öneriliyor.",
   "<b>GPU:</b> yalnızca NVIDIA ve tek GPU; çoklu GPU doğrulanmamış. Test kartı RTX 5090. Native FP8 per-token için compute capability 8.9+ gerekiyor (RTX 4090/5090, H100 sınıfı). "
   "lightx2v_kernel yalnızca Blackwell (sm_120a) için derleniyor; diğer kartlarda hangi optimizasyonların devre dışı kaldığı depoda net değil.",
   "<b>Bellek:</b> v0'ın ölçümü (720p, 16 FPS, 1.2 sn gecikme, 19 GB) v0.5'in varsayılan BF16 ayarı için geçerli değil; v0.5 için bellek rakamı verilmemiş.",
   "<b>Platform:</b> Apple Silicon desteklenmiyor (CUDA, Triton ve xformers bağımlılıkları var); Windows önerilmiyor. Emre'nin M1 Max MacBook'unda kod okunabilir ama model çalışmaz."])
N("Depo bilgisi 8 Aralık 2026'da klonlanan kopyadan (commit ad97aac, 4 Aralık 2026). Model kartlarındaki dosya boyutları ve ağırlık lisansı ayrıca kontrol edilmedi.")

# ---------- 10 ----------
H1("10. Sen bunu nasıl yaparsın")
P("Dürüst çerçeve: 1.2M kürasyonlu örnek, 30B model ve çoklu B200 ile eğitim bir kurum işi. Ama bu sistemin <b>fikirleri</b> modüler ve çoğu, açık 5B model üzerinde tek kişiyle denenebilir. "
  "Aşağıdaki seviyeler birbirinin üstüne kurulur; her biri kendi başına gösterilebilir bir çıktı verir. Donanım ve süre tahminleri benim kaba tahminimdir, makaleden değil.")
T([["Seviye", "Hedef", "Ne yaparsın", "Donanım (tahmin)"],
   ["L0 · Çalıştır", "Sistemi elinde tut", "Depoyu Docker ile kur, Iris (ve isteğe bağlı Iris-BiT) ağırlıklarını indir, Gradio demosunu çalıştır. Pipeline'ı oku: chunk döngüsü, KV cache, aksiyon enjeksiyonu. benchmark_cli ile FPS, kendi aracınla tuş-ekran gecikmesini ölç.", "1× NVIDIA GPU, tercihen kiralık RTX 5090 (test kartı); 64 GB sistem RAM. Mac'te çalışmaz"],
   ["L1 · Ölç", "Kendi fizik benchmark'ın", "30-50 vakalık mini set kur (çarpışma, düşme, yüzey, hafıza). Açık bir VLM'i hakem yap; makaledeki (T1+T2)/2 × 100/3 formülünü uygula. Hakem tutarlılığını elle etiketlediğin 20 vakayla sına.", "L0 ile aynı + VLM için API ya da ikinci GPU"],
   ["L2 · EventAlign", "Zamana bağlı olay prompt'ları", "Cross-attention'a Denk. 3-4'teki additive maskeyi ekle. 500h veri setinden küçük bir alt küme al, olay aralıklarını bir VLM ile Iris-BiT'in chunkwise prompt formatında etiketle, LoRA ile fine-tune et. L1 skoruyla önce/sonra karşılaştır: makalede olmayan ablation'ı sen üretmiş olursun.", "1-4× 48-80 GB GPU, günler mertebesi"],
   ["L3 · RSI döngüsü", "Kendini iyileştiren veri hattı", "L1 skorlarından grup açıklarını hesapla, softmax ağırlıklı örnekleme ile bir sonraki fine-tune turunun veri karışımını belirle. 2-3 tur döndür, Δ_t(g) tablosunu raporla.", "L2 ile aynı"],
   ["L4 · Kendi causal student'ın", "Uçtan uca hat", "Öğretmen olarak açık Iris-BiT'i kullan (ya da Wan2.2 TI2V-5B'den kendin eğit): aksiyon AdaLN dalı → teacher forcing → ODE distillation → self/long forcing. ABot-World'ün eğitim kodu açık olmadığı için açık eğitim kodu olan projeleri referans al (aşağıda).", "8× üst sınıf GPU, haftalar mertebesi"]], [24, 30, 82, 34])
H2("10.1 Yaslanabileceğin açık ekosistem")
B(["<b>Self-Forcing</b> (Adobe + UT Austin, NeurIPS 2025): causal distillation'ın referans yöntemi; rolling KV cache fikri buradan.",
   "<b>Matrix-Game 2.0</b> (Skywork): frame düzeyinde klavye/fare enjeksiyonu ve az adımlı causal distillation ile gerçek zamanlı model; ağırlıkları açık.",
   "<b>ForgeWM</b>: klavye/fare kontrollü Minecraft world model'ini 8 GPU'da eğitmek için açık çerçeve; açık GameFactory verisi ve Causal Forcing ile sıfırdan eğitim. L4 için en yakın şablon.",
   "<b>Micro-World</b> (AMD): Wan 2.1 tabanlı; ağırlık, tam eğitim + inference kodu ve veri seti açık. Sürekli fare ve ayrık klavye aksiyonlarını ayrı encode eden modülü AdaLN dalına alternatif olarak incelenebilir.",
   "<b>Glance Forcing</b>: çift yönlü modeli causal'a çevirmenin maliyetini ciddi düşürdüğünü öne süren yeni bir yöntem; L4'te compute'u kısmak için bakılmalı."])
H2("10.2 Mimari kararlar (kod yazmadan önce konuşulacaklar)")
B(["<b>Kapsam:</b> genel world model mi, dar bir alan mı (tek oyun, tek robot kolu, sürüş)? Dar alan veri ve compute ihtiyacını büyüklük mertebesinde düşürür.",
   "<b>Aksiyon uzayı:</b> ayrık WASD + sürekli kamera mı, yoksa metin olayları da mı? EventAlign yalnızca ikincisinde anlamlı.",
   "<b>Değerlendirme önce:</b> L1'i L2'den önce bitir. Ölçemediğin fiziği iyileştiremezsin; makalenin en zayıf yanı da bu.",
   "<b>Ses:</b> ilk sürümde dışarıda bırak. Ortak AV transformer Halo'nun işi ve 30B'de anlamlı.",
   "<b>Sunum katmanı:</b> inference Python/PyTorch'ta kalır; akış sunucusu (WebRTC/WebSocket, oturum yönetimi, girdi kuyruğu) Rust ile yazılabilir. Gecikme ölçümü bu katmanda yapılır."])
H2("10.3 İlk iki hafta için somut liste")
B(["Depoyu klonla (yapıldı: third_party/ABot-World). NVIDIA GPU'lu bir makine kirala, Docker imajını çek, Iris ağırlıklarını indir, demoyu çalıştır.",
   "Tek GPU'da FPS, VRAM ve tuş-ekran gecikmesini ölç; makaledeki 21.05 (hızlı decoder) / 16.97 (FantasyDecoder) FPS rakamlarıyla karşılaştır.",
   "Aynı sahneyi Iris-BiT ile de üret: öğretmen-öğrenci farkı L1 için iyi bir taban çizgisi.",
   "abot_world/iris/pipeline/causal_inference.py ve abot_world/iris/wan/modules/causal_model.py dosyalarını oku; chunk döngüsünün ve aksiyon enjeksiyonunun akış şemasını çıkar. Bu adım Mac'te de yapılabilir.",
   "30 vakalık fizik mini-benchmark'ını ve VLM hakem betiğini yaz.",
   "500h veri setinden 100 klip indir, formatı ve aksiyon etiketlerini incele.",
   "Karar noktası: genel mi dar alan mı; L2'ye hangi alt kümeyle girileceği."])

# ---------- 11 ----------
H1("11. Kinetra depo yapısı (öneri)")
CODE("kinetra/\n"
     "├── README.md\n"
     "├── docs/                 araştırma raporu, mimari notlar, karar kayıtları\n"
     "├── scripts/              PDF üretimi, veri indirme, ölçüm betikleri\n"
     "├── bench/                fizik mini-benchmark: vakalar, hakem, skorlayıcı   (L1)\n"
     "├── kinetra/\n"
     "│   ├── eventalign/       zaman-olay ataması ve attention maskesi          (L2)\n"
     "│   ├── rsi/              açık hesabı, softmax örnekleyici, tur kayıtları   (L3)\n"
     "│   └── train/            teacher forcing, distillation                     (L4)\n"
     "├── server/               Rust akış sunucusu, gecikme ölçümü\n"
     "└── third_party/\n"
     "    └── ABot-World/       resmi depo klonu (git'e girmez)")

# ---------- 12 ----------
H1("12. Kaynaklar")
B(["ABot-World-0.5: Reliable Physical Intelligence via Scaling. arXiv:2612.05986 · https://arxiv.org/abs/2612.05986",
   "Proje sayfası · https://amap-cvlab.github.io/ABot-World/",
   "Kod · https://github.com/amap-cvlab/ABot-World",
   "Iris · https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris · Iris-BiT · https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris-BiT",
   "Wan2.2 TI2V-5B · https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B",
   "Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion. arXiv:2506.08009",
   "Matrix-Game 2.0. arXiv:2508.13009",
   "ForgeWM · https://github.com/asdfo123/ForgeWM",
   "Micro-World (AMD) · https://rocm.blogs.amd.com/artificial-intelligence/micro-world/README.html",
   "Glance Forcing. arXiv:2610.20220 · Rolling Forcing. arXiv:2509.25161"])

def footer(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(MUT)
    c.drawString(20 * mm, 10 * mm, "Kinetra · ABot-World-0.5 derin araştırma")
    c.drawRightString(190 * mm, 10 * mm, str(d.page)); c.restoreState()

out = sys.argv[1] if len(sys.argv) > 1 else "docs/kinetra-arastirma.pdf"
SimpleDocTemplate(out, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                  title="Kinetra: ABot-World-0.5 derin araştırma", author="Emre").build(story, onLaterPages=footer)
print("ok", out)
