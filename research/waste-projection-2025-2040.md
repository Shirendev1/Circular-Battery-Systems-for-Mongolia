# Хаягдал батарейн төсөөлөл, 2025–2040 / Battery End-of-Life Projection, 2025–2040

**Төлөв:** Хувилбарт тооцоо (v0.1, 2026 оны 12 сар). Таамаглал биш, хувилбарууд.
**Status:** Scenario estimate (v0.1, December 2026). Scenarios, not forecasts.

Загвар: [models/waste_projection.py](../models/waste_projection.py) · Өгөгдөл: [data/waste-projection-2025-2040.csv](../data/waste-projection-2025-2040.csv)

[English version below](#english)

![Хаягдах батарей, тонн/жил](figures/waste-projection.svg)

## Гол дүгнэлт

1. **Хаягдал батарей 2031 онд биш, яг одоо гарч байна.** Монголын тээврийн хэрэгслийн ≈45% нь гибрид бөгөөд ихэнх нь Японоос хуучин орж ирсэн. Суурь хувилбараар жилд **≈40,000 гибрид батарей (≈1,800 тонн)** ашиглалтаас гарч байна. 2026–2030 онд нийт ≈9,700 тонн болно.
2. **Цахилгаан машины батарей суурь хувилбараар 2035 он хүртэл бага** (жилд 400 тонноос доош). Харин 2040 онд гибридтэй тэнцэх (≈1,700 тонн) хэмжээнд хүрнэ. Өндөр хувилбараар 2040 онд ≈9,300 тонн болж огцом өснө.
3. **Хар тугалгат аккумулятор хамгийн их урсгал** (жилд ≈5,800 тонн, 2040 онд ≈9,400 тонн). Налайхад 2024 оноос ажиллаж буй дахин боловсруулах үйлдвэр бий тул энэ урсгалд цуглуулалт, бүртгэл, хяналт илүү чухал.
4. **Хамгийн их тодорхойгүй зүйл:** гибрид машины бодит тоо, батарей нь жилд хэдэн хувиар эвдэрдэг вэ. Энэ хоёр тоо өөрчлөгдөхөд дүн 2 дахин зөрнө (≈1,000–3,800 тонн).

## Оношилгооны лабораторид ямар утгатай вэ

- Гибрид батарейг өнөөдөр албан бус засварын газрууд элемент сольж «сэргээж» байна. Үлдсэнийг нь хаяж байна. Энэ бол лабораторийн A/B/C/D ангиллын **шууд хэрэглээ**: аль батарейг дахин ашиглах, засах, материалд нь шилжүүлэх, тусгаарлахыг шийдэх.
- 18 сарын пилот жилийн урсгалын ≈1–2%-ийг (жишээ нь 300–800 батарей) хүлээн авахад хангалттай. Энэ нь хэмжээ, зардлыг бодит өгөгдлөөр нотолно.
- Цахилгаан машины лити-ион батарейн том урсгал 2035 оноос хойш ирнэ. Пилот нь тэр үед бэлэн туршлага, SOP, мэдээллийн сантай болох боломж олгоно.
- Иймд **том үйлдвэрийг одоо барих шаардлагагүй**, харин оношилгоо, ангиллын чадавхыг одоо бий болгох хэрэгтэй гэсэн README-ийн дүгнэлтийг энэ тооцоо дэмжиж байна.

## Гол үзүүлэлтүүд (суурь хувилбар)

| Он | Цахилгаан машин (ширхэг / тонн) | Гибрид (ширхэг / тонн) | Хар тугалгат (ширхэг / тонн) |
|---|---:|---:|---:|
| 2025 | 18 / 6 | 40,500 / 1,822 | 321,000 / 5,781 |
| 2030 | 173 / 61 | 44,700 / 2,012 | 410,000 / 7,378 |
| 2035 | 898 / 358 | 44,700 / 2,012 | 464,000 / 8,348 |
| 2040 | 4,022 / 1,726 | 38,400 / 1,728 | 525,000 / 9,445 |

Бага ба өндөр хувилбарыг CSV файлаас харна уу.

## Таамаглал

| Урсгал | Үзүүлэлт | Бага / Суурь / Өндөр | Эх сурвалж |
|---|---|---|---|
| Цахилгаан машин | 2025 оны эцсийн тоо | 2,200 | 2025.10-д 2,011 (Зам, тээврийн хөгжлийн яам, UNESCAP) |
| | Жилийн өсөлт 2026–2035 | 22.5% / 37.5% / 55% | [ev-projections-scenarios.json](../data/ev-projections-scenarios.json); 2036 оноос хоёр дахин бага |
| | Батарейн дундаж наслалт (Weibull, k=3.5) | 12 / 10 / 8 жил | Хүйтэн уур амьсгал, хуучин импорт насыг богиносгоно |
| | Батарейн хэмжээ | 50 → 65 кВт·ц | 6.7 кг/кВт·ц |
| Гибрид | 2025 оны тоо | 370k / 450k / 630k | Тээврийн хэрэгслийн ≈45%; идэвхтэй парк 0.92 сая (2024) – 1.4 сая бүртгэлтэй (2025) |
| | Жилд эвдрэх батарейн хувь | 7% / 9% / 12% | Таамаг; хуучин, импортын парк |
| | Батарейн жин | 40 / 45 / 50 кг | Prius NiMH батарей ≈40–55 кг |
| Хар тугалгат | 2024 оны идэвхтэй парк | 917,653 | ҮСХ (CEIC-ээр дамжуулан) |
| | Ашиглалтын хугацаа | 3.5 / 3.0 / 2.5 жил | Хүйтэн өвөл насыг богиносгоно |
| | Дундаж жин | 16 / 18 / 20 кг | Суудлын ба ачааны машины холимог |

## Хязгаарлалт

- Нарны эрчим хүчний систем (малчин өрх), гар утас, цахилгаан скүүтер, үйлдвэрийн нөөц батарейг хараахан тооцоогүй.
- Цахилгаан машины 2018–2022 оны тоо, гибридийн эвдрэлийн хувь нь албан ёсны эх сурвалжгүй таамаг.
- Дахин ашиглах (second-life) урсгалыг хасаагүй. Энд «анхны хэрэглээнээс гарсан» батарейг тоолсон.
- Тэмдэглэл: [data-sources.md](data-sources.md)-д өмнө нь «~95% Li-ion / ~5% LFP» гэж алдаатай бичсэн байсныг зассан. LFP нь лити-ион батарейн нэг төрөл бөгөөд 2024 онд Хятадын цахилгаан машины батарейн ≈75% нь LFP байв.
- Өмнөх тооцоо (өндөр хувилбараар 2031 онд 424 тонн) энэ загвараар 190 тонн гарсан. 2023 оноос өмнөх цахилгаан машин цөөн тул энэ загвар илүү бага дүн өгч байна.

## Дараагийн алхам: өгөгдөл баталгаажуулах

1. Цагдаагийн ерөнхий газар / Зам, тээврийн хөгжлийн яамнаас **гибрид машины тоог түлшний төрлөөр** авах.
2. Гаалийн ерөнхий газраас **батарейн импорт** (HS 8507: 8507.10 хар тугалгат, 8507.50 NiMH, 8507.60 лити-ион) авах.
3. Гибрид засварын 5–10 газраас **сард хэдэн батарей солидог вэ** гэдгийг судалгаагаар асуух. Энэ нь эвдрэлийн хувийн хамгийн чухал баталгаа.

---

<a id="english"></a>
## English

### Key findings
1. **End-of-life batteries are arriving now, not in 2031.** About 45% of Mongolia's vehicles are hybrids, mostly imported used from Japan. In the base scenario ≈40,000 hybrid packs (≈1,800 t) reach end of life every year; ≈9,700 t over 2026–2030.
2. **EV batteries stay small until about 2035** (under 400 t/year in the base case) and reach the hybrid stream's level (≈1,700 t) around 2040. In the high scenario they climb steeply to ≈9,300 t by 2040.
3. **Lead-acid starter batteries are the largest stream** (≈5,800 t/year now, ≈9,400 t in 2040). A lead-acid recycler has operated in Nalaikh since 2024, so collection and traceability are the gap.
4. **Biggest uncertainty:** the real hybrid count and annual pack failure rate. They move the result by a factor of two (≈1,000–3,800 t).

### What it means for the diagnostics lab
- Hybrid packs are today "reconditioned" informally by cell swapping, and the rest is discarded. That is exactly the decision the lab's A/B/C/D grading makes.
- An 18-month pilot handling ≈1–2% of the annual hybrid flow (300–800 packs) is enough to prove volumes and costs with real data.
- The large lithium-ion EV wave comes after 2035. The pilot builds the SOPs, data and skills needed before it arrives.
- This supports the repository's conclusion: **no large plant now; build diagnostics and sorting capacity now.**

Base-case figures are in the table above; low/high scenarios are in the CSV. Assumptions and limitations are in the tables above (Mongolian); every number is also set in `ASSUMPTIONS` at the top of the model.

### Sources
- Ministry of Road and Transport, *Current status of electric vehicles in Mongolia*, UNESCAP, 2025 (2,011 EVs, 1.4 M registered vehicles): https://www.unescap.org/sites/default/d8files/event-documents/Session2.1_Ministry_of_Road_and_Transport.pdf
- Malay Mail, *Where do Toyota Prius cars go to die?*, April 2026 (≈45% hybrids): https://www.malaymail.com/news/life/2026/04/11/where-do-toyota-prius-cars-go-to-die-mongolia-emerges-as-end-of-life-market-for-japans-ageing-hybrids-and-their-toxic-batteries/215962
- CEIC / NSO, number of registered (inspected) vehicles, Dec 2024: https://www.ceicdata.com/en/indicator/mongolia/number-of-registered-vehicles
