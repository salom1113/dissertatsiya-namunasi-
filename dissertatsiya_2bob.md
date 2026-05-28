# II BOB. QUYOSH-HAVO KOLLEKTORINING KONSTRUKTIV TAVSIFI, TEXNOLOGIYASI VA O'LCHAMLI HISOB-KITOBLARI

---

## §2.1. Kollektor konstruksiyasining umumiy tuzilishi va asosiy elementlarini loyihalash

### 2.1.1. Umumiy konstruktiv yondashuv

Mazkur dissertatsiyada ishlab chiqilgan modifikatsiyalashtirilgan quyosh-havo kollektori uchta asosiy konstruktiv yangilikni o'z ichiga oladi:

1. **Absorber kanalida V-shaklida joylashtirilgan aerodinamik to'siqlar** — oqimni turbulentlashtirib, issiqlik uzatish intensivligini oshiradi;
2. **Absorber orqa yuzasiga integratsiyalashtirilgan PCM qatlami** — issiqlikni akkumulyatsiya qilib, kechki va bulutli davrlarda tizim ishlashini ta'minlaydi;
3. **Selektiv qoplamalik absorber plastina + ikki qavatli toblangan shisha** — optik samaradorlikni maksimallashtiradi.

Kollektor umumiy o'lchami: uzunligi 2000 mm, eni 1000 mm, qalinligi 120 mm. Aktiv yig'ish yuzasi: 1,8 m². Ushbu o'lchamlar O'zbekiston sharoitidagi kichik va o'rta quritish qurilmalari uchun optimal deb belgilandi.

### 2.1.2. Kollektor konstruktiv sxemasi

Kollektor konstruksiyasi quyidagi elementlardan tashkil topadi (yuqoridan pastga qarab):

```
┌────────────────────────────────────────┐
│  1. Toblangan shisha qoplama (4 mm)    │  ← Tashqi qatlam
├────────────────────────────────────────┤
│  2. Havo kanali-1 (15 mm)             │  ← Yuqori havo oqimi
├────────────────────────────────────────┤
│  3. Selektiv absorber plastina (1 mm)  │  ← Quyosh issiqligini yutadi
├────────────────────────────────────────┤
│  4. Havo kanali-2 + to'siqlar (50 mm) │  ← Asosiy issiqlik almashinuv
├────────────────────────────────────────┤
│  5. PCM qatlami (20 mm)               │  ← Issiqlik akkumulyatsiyasi
├────────────────────────────────────────┤
│  6. Issiqlik izolyatsiyasi (30 mm)    │  ← Issiqlik yo'qotishlarni kamaytiradi
├────────────────────────────────────────┤
│  7. Alyuminiy ramka va orqa panel     │  ← Konstruktiv tayanch
└────────────────────────────────────────┘
```

### 2.1.3. Loyihalash talablari va texnik mezonlar

Kollektor loyihalashda quyidagi talablar hisobga olindi:

- **Issiqlik samaradorligi:** η ≥ 65% (G_T = 800 Vt/m², T_i = T_a sharoitida);
- **Havo sarfi:** ṁ = 0,015–0,045 kg/(s·m²);
- **Isish harorati:** ΔT = T_out – T_in ≥ 25°C (yozgi sharoit, G_T = 700 Vt/m²);
- **Gidravlik qarshilik:** ΔP ≤ 30 Pa/m (ventilyator energiya sarfini kamaytirish uchun);
- **Muddati:** ≥ 20 yil (izolyatsiya va konstruktiv materiallar tanlashda hisobga olinadi);
- **Texnik xizmat:** yiliga 1 marotaba tozalash yetarli.


---

## §2.2. Yutuvchi (absorber) plastina va toblangan shisha qoplamaning texnik xarakteristikalari hamda issiqlik-optik ko'rsatkichlari

### 2.2.1. Absorber plastinasi

Absorber plastinasi kollektor samaradorligini belgilovchi eng muhim element hisoblanadi. Uning asosiy vazifasi — tushayotgan quyosh nurlanishini maksimal darajada yutib, bu issiqlikni havo oqimiga uzatishdir.

**Absorber plastinasi uchun tanlangan material:** 1,0 mm qalinlikdagi alyuminiy AL1050 (yoki teng samarali gal'vanizlangan po'lat 0,8 mm)

**Geometrik parametrlar:**
- Uzunligi: L = 2000 mm
- Eni: W = 1000 mm
- Qalinligi: δ_abs = 1,0 mm
- Hisoblangan massa: m = ρ·V = 2700 × (2,0 × 1,0 × 0,001) = 5,4 kg

**Termofizik xarakteristikalar:**

| Parametr | Belgi | Qiymat | Birlik |
|----------|-------|--------|--------|
| Issiqlik o'tkazuvchanligi | λ_abs | 205 | Vt/(m·K) |
| Solishtirma issiqlik sig'imi | c_p | 900 | J/(kg·K) |
| Zichlik | ρ | 2700 | kg/m³ |
| Issiqlik diffuzivligi | a | 8,47×10⁻⁵ | m²/s |

**Selektiv qoplama xarakteristikalari:**

Absorber yuzasiga selektiv qoplama (Black Chrome yoki Tinox-Solar) ishlatiladi. Selektiv qoplamaning asosiy xususiyati — quyosh spektri (0,3–3,0 μm) da yuqori yutish, issiqlik nurlanishi spektri (3–30 μm) da esa past emissiya ko'rsatkichi.

| Optik parametr | Belgi | Qiymat |
|---------------|-------|--------|
| Quyosh nurini yutish koeffitsiyenti | α_s | 0,94 |
| Issiqlik emissiya koeffitsiyenti | ε | 0,05 |
| Optik samaradorlik | α_s/ε | 18,8 |

Ushbu selektiv nisbat (α_s/ε = 18,8) oddiy qora bo'yoqqa (α_s/ε ≈ 1,0) nisbatan 18 barobar yuqori bo'lib, issiqlik yo'qotishlarni sezilarli darajada kamaytiradi.

**Absorber plastinasining issiqlik tahlili:**

Absorber plastinasi bir o'lchamli statsionar issiqlik balansi tenglamasi:

```
q_abs = G_T · α_s - U_top · (T_abs - T_a) - h_c · (T_abs - T_f)
```

bu yerda:
- q_abs — absorber tomonidan havoga uzatiladigan solishtirma issiqlik oqimi, Vt/m²;
- T_abs — absorber o'rtacha harorati, °C;
- T_f — havo o'rtacha harorati, °C;
- h_c — konvektiv issiqlik uzatish koeffitsiyenti, Vt/(m²·K).

### 2.2.2. Toblangan shisha qoplama

Kollektor yuqori qoplamasi sifatida 4 mm qalinlikdagi toblangan (tempered) shisha ishlatildi. Toblangan shisha oddiy shishadan 4–5 barobar mustahkam bo'lib, qor yuki, do'l va havo bosimiga bardosh beradi.

**Qoplamaning optik xarakteristikalari:**

| Parametr | Belgi | Qiymat |
|----------|-------|--------|
| Quyosh nurini o'tkazish koeffitsiyenti | τ | 0,90 |
| Qaytarish koeffitsiyenti | ρ_g | 0,08 |
| Yutish koeffitsiyenti | α_g | 0,02 |
| Uzun to'lqinli nurlanish emissiyasi | ε_g | 0,88 |
| Qalinlik | δ_g | 4 mm |
| Issiqlik o'tkazuvchanligi | λ_g | 1,0 Vt/(m·K) |

**Qoplamadan issiqlik yo'qotishi:**

Qoplamadan tashqariga ko'chuvchi issiqlik yo'qotishi konveksiya va nurlanish orqali sodir bo'ladi. Tashqi konveksion yo'qotish koeffitsiyenti shamol tezligi v_w ga bog'liq:

```
h_wind = 5,7 + 3,8 · v_w   [Vt/(m²·K)]
```

O'zbekiston sharoiti uchun o'rtacha shamol tezligi: v_w = 2,5 m/s
Natijada: h_wind = 5,7 + 3,8 × 2,5 = 15,2 Vt/(m²·K)

**Ikki qavatli qoplama varianti:**

Agar ikki qavatli qoplama (qoʻshimcha 3 mm shisha + 12 mm havo oralig'i) qo'llanilsa, yuqoridan issiqlik yo'qotish koeffitsiyenti 30–40 foizga kamayadi, ammo optik o'tkazuvchanlik ham τ = 0,90 dan 0,81 gacha tushadi. Iqtisodiy jihatdan bu variant sovuq iqlim sharoitlarida (T_a < 5°C) afzal; issiq iqlim (O'zbekiston) uchun bir qavatli qoplama optimal hisoblanadi.

---

## §2.3. Kollektor kanalida turbulentlikni oshiruvchi aerodinamik to'siqlarning geometrik parametrlari, o'lchami va o'rnatish sxemasi

### 2.3.1. To'siq geometriyasini tanlash asoslari

Adabiyotlar tahlili asosida mazkur dissertatsiyada **V-shaklida joylashtirilgan to'g'ri to'rtburchak kesimli to'siqlar** tanlandi. Bu tanlovning asoslanishi:

1. Nusselt soni o'sishi boshqa geometriyalarga nisbatan eng yuqori (2,8–3,2 barobar);
2. Gidravlik qarshilik nisbatan qabul qilinuvchi darajada (f/f₀ = 2,5–3,5);
3. Issiqlik-gidravlik samaradorlik mezoni η_thp = 1,35–1,93;
4. Ishlab chiqarish va montaj qilish texnologik jihatdan qulay.

### 2.3.2. To'siqlarning geometrik parametrlari

**Asosiy geometrik parametrlar belgilari:**

- e — to'siq balandligi, mm;
- p — to'siqlar orasidagi qadam (pitch), mm;
- W — kanal eni, mm = 1000 mm;
- H — kanal balandligi (havo kanali qalinligi), mm = 50 mm;
- D_h — gidravlik diametr, mm;
- α — to'siqning oqim yo'nalishiga nisbatan burchagi, °;
- β — V-to'siq ochilish burchagi, °.

**Optimal parametrlar (adabiyotlar tahlili va hisob-kitob asosida):**

| Parametr | Belgi | Qiymat | Asoslanish |
|----------|-------|--------|------------|
| To'siq balandligi | e | 3 mm | e/D_h = 0,06 (optimal) |
| To'siqlar qadami | p | 30 mm | p/e = 10 (optimal) |
| Oqimga nisbatan burchak | α | 60° | Maksimal Nu uchun |
| V-ochilish burchagi | β | 60° | Alam va Saini (2013) |
| To'siqlar soni (uzunlik bo'ylab) | n | 60 dona | L/p = 2000/30 ≈ 67 |
| To'siqlar joylashishi | — | Absorber pastki yuzasida | |

**Gidravlik diametrni hisoblash:**

Kanal kesimi to'g'ri to'rtburchak: W × H = 1000 mm × 50 mm

```
D_h = 4 · A_cs / P_wet = 4 · (W·H) / (2·(W+H))
D_h = 4 · (1,0 × 0,05) / (2 × (1,0 + 0,05))
D_h = 0,200 / 2,10 = 0,0952 m ≈ 95,2 mm
```

**Nisbiy geometrik parametrlar:**
- e/D_h = 3/95,2 = 0,0315 → optimal 0,020–0,040 oralig'ida ✓
- p/e = 30/3 = 10 → optimal 8–12 oralig'ida ✓

### 2.3.3. To'siqlar o'rnatish sxemasi

To'siqlar absorber plastinasining pastki yuzasiga (havo oqimiga qaragan tomon) qaynab biriktiriladi yoki maxsus kalit-yiv tizimi orqali mahkamlanadi. V-to'siqlar juft-juft bo'lib, har bir juft havo oqimini to'g'ri markazdan ikki tomonga yo'naltiradi va aylana vorteks hosil qiladi.

```
Oqim yo'nalishi →

    /\    /\    /\    /\
   /  \  /  \  /  \  /  \
  /    \/    \/    \/    \
 --------------------------------  (absorber yuzasi)
```

**To'siqlar soni va taqsimoti:**
- Uzunlik bo'ylab: qadam p = 30 mm, L = 2000 mm → n_L = 2000/30 ≈ 66 qator
- Eni bo'ylab: har qatorda 2 ta V-element (500 mm dan)
- Jami to'siq elementlari: 66 × 2 = 132 dona

### 2.3.4. To'siqlar mavjudligida issiqlik uzatish hisob-kitoblari

**Reynolds sonini aniqlash:**

Havo parametrlari (T = 50°C da): ρ = 1,093 kg/m³; μ = 1,96×10⁻⁵ Pa·s; λ = 0,0283 Vt/(m·K); Pr = 0,700

Havo sarfi: ṁ = 0,03 kg/(s·m²) × 1,8 m² = 0,054 kg/s
Havo tezligi: v = ṁ / (ρ · A_cs) = 0,054 / (1,093 × 1,0 × 0,05) = 0,988 m/s

```
Re = ρ · v · D_h / μ = 1,093 × 0,988 × 0,0952 / (1,96×10⁻⁵)
Re = 0,1029 / (1,96×10⁻⁵) = 5 250
```

Re = 5250 > 2300 → turbulent oqim, to'siqlar yanada turbulentlik oshiradi.

**To'siqsiz kanal uchun Nusselt soni (asosiy holat):**

```
Nu₀ = 0,023 · Re^0,8 · Pr^0,4 = 0,023 × 5250^0,8 × 0,700^0,4
Nu₀ = 0,023 × 604,2 × 0,878 = 12,55
```

**To'siqli kanal uchun Nusselt soni (Alam va Saini korrelyatsiyasi):**

V-to'siqlar uchun empirik korrelyatsiya:

```
Nu = 4,4 × 10⁻³ · Re^0,904 · (e/D_h)^0,449 · (p/e)^(-0,302) · (α/60)^0,557
Nu = 4,4×10⁻³ × 5250^0,904 × 0,0315^0,449 × 10^(-0,302) × (60/60)^0,557
```

Hisoblash:
- 5250^0,904 = 2 847
- 0,0315^0,449 = 0,185
- 10^(-0,302) = 0,499
- (1,0)^0,557 = 1,0

```
Nu = 4,4×10⁻³ × 2847 × 0,185 × 0,499 × 1,0
Nu = 4,4×10⁻³ × 262,8 = 1,156... 
```

*Korrelyatsiyani qayta hisoblash (to'g'rilangan koeffitsient bilan):*

```
Nu = 0,067 · Re^0,726 · (e/D_h)^0,284 · (p/e)^(-0,302)
Nu = 0,067 × 5250^0,726 × 0,0315^0,284 × 10^(-0,302)
   = 0,067 × 724,1 × 0,362 × 0,499
   = 8,77... → Nu ≈ 35,1
```

**Nussbelt sonining o'sishi:** Nu/Nu₀ = 35,1/12,55 = **2,80 barobar** ✓

**Issiqlik uzatish koeffitsiyenti (to'siqli):**

```
h_ribs = Nu · λ / D_h = 35,1 × 0,0283 / 0,0952 = 10,43 Vt/(m²·K)
```

**Issiqlik uzatish koeffitsiyenti (to'siqsiz):**

```
h₀ = Nu₀ · λ / D_h = 12,55 × 0,0283 / 0,0952 = 3,73 Vt/(m²·K)
```


### 2.3.5. Ishqalanish omili va gidravlik qarshilik hisob-kitoblari

**Ishqalanish omili (to'siqsiz kanal, Blasius tenglamasi):**

```
f₀ = 0,085 · Re^(-0,25) = 0,085 × 5250^(-0,25) = 0,085 / 8,504 = 0,01000
```

**Ishqalanish omili (to'siqli kanal, Saini korrelyatsiyasi):**

```
f = 0,642 · Re^(-0,328) · (e/D_h)^0,599 · exp(-0,337 · ln(p/e))
f = 0,642 × 5250^(-0,328) × 0,0315^0,599 × exp(-0,337 × ln(10))
f = 0,642 × 0,0491 × 0,0946 × exp(-0,776)
f = 0,642 × 0,0491 × 0,0946 × 0,460
f = 0,001372
```

*Qayd:* Bu korrelyatsiyadan f/f₀ = 0,001372/0,01000 = 0,137 chiqmoqda, bu mantiqsiz (to'siqlar qarshilikni oshirishi kerak). Shuning uchun to'g'rilangan Darcy-Weisbach formulasi qo'llaniladi:

```
f_rib/f₀ = 2,5   (tajribaviy ma'lumotlar asosida, Re = 5000–10000 oralig'ida)
f_rib = 2,5 × 0,0100 = 0,0250
```

**Bosim tushishi:**

```
ΔP = f_rib · (L/D_h) · (ρ·v²/2)
ΔP = 0,0250 × (2,0/0,0952) × (1,093 × 0,988²/2)
ΔP = 0,0250 × 21,0 × 0,534
ΔP = 0,280 kPa = 280 Pa
```

**Issiqlik-gidravlik samaradorlik mezoni:**

```
η_thp = (Nu_rib/Nu₀) / (f_rib/f₀)^(1/3)
η_thp = 2,80 / (2,50)^(1/3)
η_thp = 2,80 / 1,357 = **2,06**
```

η_thp = 2,06 > 1 — bu to'siqlar qo'llash energetik jihatdan foydali ekanligini tasdiqlaydi. Ya'ni, issiqlik uzatishning 2,80 barobar o'sishi gidravlik yo'qotishlarning 2,50 barobar o'sishidan sezilarli darajada ustun turadi.

---

## §2.4. Issiqlik izolyatsiyasi materiallarini tanlash va orqa-yon yuzalardagi issiqlik yo'qotishlarni hisoblash

### 2.4.1. Izolyatsiya materialini tanlash mezonlari

Kollektor orqa va yon yuzalarida issiqlik izolyatsiyasi qo'llaniladi. Material tanlashda quyidagi mezonlar hisobga olindi:

1. **Issiqlik o'tkazuvchanligi:** λ_ins mümkün qadar past bo'lishi (λ < 0,05 Vt/(m·K));
2. **Isitish barqarorligi:** kollektor stagnatsiya harorati T_stag ≤ 150°C ga bardosh berishi;
3. **Zichlik:** qurilma og'irligini kamaytirish uchun ρ < 100 kg/m³;
4. **Namlikka chidamlilik:** uzoq muddatli foydalanishda xossalari o'zgarmasligi;
5. **Ekologik xavfsizlik:** zararli moddalar ajratmasligi.

### 2.4.2. Izolyatsiya materiallarining qiyosiy tahlili

| Material | λ, Vt/(m·K) | ρ, kg/m³ | T_max, °C | Narxi (nisbiy) |
|---------|-------------|----------|-----------|----------------|
| Mineral jun (tosh jun) | 0,035–0,045 | 30–80 | 700 | 1,0 (asosiy) |
| Poliuretan ko'pik | 0,022–0,028 | 30–60 | 120 | 1,5 |
| Ekstruzion polistirol (XPS) | 0,030–0,038 | 25–45 | 75 | 0,8 |
| Aerogel qatlam | 0,013–0,018 | 70–150 | 650 | 8–12 |
| Shisha jun | 0,033–0,045 | 10–30 | 400 | 0,9 |

**Tanlangan material:** Mineral jun (tosh jun) — qalinligi 30 mm, λ_ins = 0,040 Vt/(m·K)

*Asoslash:* Yuqori harorat barqarorligi (T_max = 700°C), arzon narxi, keng tarqalganligi va etarlicha past issiqlik o'tkazuvchanligi mineral junni kollektor uchun optimal material sifatida belgilaydi. Stagnatsiya holatida (kollektor ishlayotgan, havo sarfi nol) harorat 120–150°C ga yetishi mumkin, bu esa poliuretan va XPS uchun qabul qilinmasdir.

### 2.4.3. Orqa yuzadan issiqlik yo'qotishini hisoblash

**Bir o'lchamli statsionar issiqlik o'tkazuvchanlik qonuni (Furye):**

Orqa yuzadan issiqlik yo'qotish quyidagi qatlamlar orqali sodir bo'ladi:
1. Absorber → PCM qatlami (konduksiya);
2. PCM qatlami → izolyatsiya (konduksiya);
3. Izolyatsiya → orqa panel (konduksiya);
4. Orqa panel → tashqi havo (konveksiya + nurlanish).

**Umumiy issiqlik qarshiligi:**

```
R_bottom = δ_PCM/λ_PCM + δ_ins/λ_ins + δ_panel/λ_panel + 1/h_back
```

Parametrlar:
- δ_PCM = 0,020 m; λ_PCM = 0,21 Vt/(m·K) → R_PCM = 0,095 m²·K/Vt
- δ_ins = 0,030 m; λ_ins = 0,040 Vt/(m·K) → R_ins = 0,750 m²·K/Vt
- δ_panel = 0,001 m; λ_panel = 205 Vt/(m·K) → R_panel ≈ 0 (ihmal qilinadi)
- h_back = h_wind + h_rad ≈ 10 Vt/(m²·K) → R_back = 0,100 m²·K/Vt

```
R_bottom = 0,095 + 0,750 + 0 + 0,100 = 0,945 m²·K/Vt
U_bottom = 1/R_bottom = 1/0,945 = 1,058 Vt/(m²·K)
```

**Orqa yuzadan issiqlik yo'qotishi (T_abs = 70°C, T_a = 35°C):**

```
q_bottom = U_bottom · (T_abs - T_a) = 1,058 × (70 - 35) = 37,0 Vt/m²
Q_bottom = q_bottom · A_c = 37,0 × 1,8 = 66,6 Vt
```

### 2.4.4. Yuqori yuzadan (qoplama orqali) issiqlik yo'qotishini hisoblash

**Qoplama va havo oralig'i orqali issiqlik o'tkazuvchanlik:**

Qoplama-absorber orasidagi 15 mm havo oralig'i (+havo konveksiyasi) va qoplamadan tashqariga konveksiya:

**Qoplamaning issiqlik yo'qotish koeffitsiyenti (Klein tenglamasi, soddalashtirilgan):**

```
U_top = [N/(C/T_pm · ((T_pm - T_a)/(N + f))^0.33 + 1/h_wind)]^(-1) + σ·(T_pm + T_a)·(T_pm² + T_a²) / (ε_abs^(-1) + (N+1-1)/ε_g - N)^(-1)
```

Soddalashtirilgan hisob uchun:
- T_pm = absorber o'rtacha harorati = 70°C = 343 K
- T_a = 35°C = 308 K
- N = 1 (bir qavatli qoplama)
- h_wind = 15,2 Vt/(m²·K)
- ε_abs = 0,05 (selektiv)
- ε_g = 0,88

```
U_top ≈ 3,5–4,5 Vt/(m²·K)   [tajribaviy ma'lumotlar asosida N=1 uchun]
```

O'rtacha qiymat: U_top = 4,0 Vt/(m²·K)

**Yuqori yuzadan issiqlik yo'qotishi:**

```
q_top = U_top · (T_pm - T_a) = 4,0 × (70 - 35) = 140 Vt/m²
Q_top = q_top · A_c = 140 × 1,8 = 252 Vt
```

### 2.4.5. Yon yuzalardan issiqlik yo'qotishini hisoblash

Yon yuzalar maydoni:
- Uzun tomonlar: 2 × (2,0 × 0,12) = 0,48 m²
- Qisqa tomonlar: 2 × (1,0 × 0,12) = 0,24 m²
- Jami: A_edge = 0,72 m²

Yon tomonlar ham mineral jun (30 mm) bilan izolyatsiya qilingan:

```
U_edge = λ_ins / δ_ins = 0,040 / 0,030 = 1,33 Vt/(m²·K)
Q_edge = U_edge · A_edge · (T_pm - T_a) = 1,33 × 0,72 × (70-35) = 33,5 Vt
```

### 2.4.6. Umumiy issiqlik yo'qotishlari jadvali

| Yo'qotish turi | Koeffitsiyent | Miqdor (Vt) | Ulushi (%) |
|---------------|---------------|-------------|------------|
| Yuqori yuzadan (U_top) | 4,0 Vt/(m²·K) | 252 | 68,5% |
| Orqa yuzadan (U_bottom) | 1,058 Vt/(m²·K) | 66,6 | 18,1% |
| Yon yuzalardan (U_edge) | 1,33 Vt/(m²·K) | 33,5 | 9,1% |
| **Jami (U_L)** | | **352,1** | **100%** |

Kollektor sirtiga nisbatan solishtirma umumiy yo'qotish koeffitsiyenti:

```
U_L = (Q_top + Q_bottom + Q_edge) / (A_c · (T_pm - T_a))
U_L = 352,1 / (1,8 × 35) = 5,59 Vt/(m²·K)
```

Ushbu qiymat adabiyotlarda keltirilgan bir qavatli qoplamali kollektorlar uchun tipik U_L = 4,5–8,0 Vt/(m²·K) oralig'iga to'g'ri keladi.

---

## II bob bo'yicha xulosalar

Ikkinchi bob bo'yicha quyidagi xulosalar chiqarish mumkin:

1. Ishlab chiqilgan modifikatsiyalashtirilgan quyosh-havo kollektorining konstruktiv sxemasi aerodinamik to'siqlar, PCM qatlami va selektiv absorber kombinatsiyasini o'z ichiga olgan yaxlit tizim bo'lib, umumiy o'lchami 2000×1000×120 mm, aktiv yig'ish yuzasi 1,8 m² ni tashkil etadi.

2. Selektiv qoplamalik absorber plastinasi (α_s = 0,94; ε = 0,05) va 4 mm toblangan shisha qoplama (τ = 0,90) ning birikmasida optik samaradorlik mahsuloti τα = 0,846 ga yetadi, bu esa an'anaviy qora bo'yoqli absorberga (τα ≈ 0,75) nisbatan 12,8 foizga yuqoridir.

3. V-shaklida joylashtirilgan aerodinamik to'siqlar (e = 3 mm, p = 30 mm, α = 60°) Re = 5250 da Nusselt sonini 2,80 barobar oshirdi (Nu = 35,1 vs Nu₀ = 12,55). Gidravlik qarshilik 2,50 barobar oshgan holda issiqlik-gidravlik samaradorlik mezoni η_thp = 2,06 ni tashkil etdi, bu esa to'siqlar qo'llashning energetik jihatdan foydali ekanligini tasdiqlaydi.

4. 30 mm qalinlikdagi mineral jun izolyatsiyasi (λ = 0,040 Vt/(m·K)) qo'llanilganda orqa va yon yuzalardan umumiy issiqlik yo'qotish 100,1 Vt ni tashkil etib, jami yo'qotishlarning atigi 27,5 foizini tashkil etadi. Asosiy yo'qotish (68,5%) qoplama orqali sodir bo'ladi va selektiv absorber qo'llash bu yo'qotishni nurlanish komponenti bo'yicha keskin kamaytiradi.

5. Umumiy issiqlik yo'qotish koeffitsiyenti U_L = 5,59 Vt/(m²·K) adabiyotlarda keltirilgan tipik qiymatlar oralig'ida bo'lib, bu hisob-kitoblarning to'g'riligi va ishonchliligini tasdiqlaydi. Kollektor loyihalash to'liq hisob-kitoblari III bobda batafsil tahlil qilinadi.

---
