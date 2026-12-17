# Пилот лабораторийн төсвийн урьдчилсан тооцоо / Preliminary Pilot Budget

**Төлөв:** Урьдчилсан тооцоо (v0.1, 2026 оны 12 сар). Нийлүүлэгчийн үнийн санал авсны дараа шинэчилнэ.
**Status:** Preliminary estimate (v0.1, December 2026). To be updated once supplier quotes are received.

Төсөл: [Батарейн оношилгооны лабораторийн пилот (18 сар)](../proposals/battery-diagnostics-lab-pilot-mn.md)

## Үндсэн таамаглал / Key assumptions

| Таамаглал | Утга | Тайлбар |
|---|---|---|
| Ханш / Exchange rate | 1 USD = 3,600 ₮ | 2026 оны 12-р сарын зах зээлийн ханшийг тойруулсан |
| Хугацаа / Duration | 18 сар | Байр, ашиглалтын зардал 4–18 сард |
| Ажил олгогчийн НДШ / Employer social insurance | 12.5% | Салбарын ангиллаар баталгаажуулна |
| Нөөц зардал / Contingency | 10% | Шууд зардлаас |
| Цалин / Salaries | 2.8–5.0 сая ₮/сар | Улсын дундаж ≈ 2.9 сая ₮/сар (2026); мэргэжлийн инженерт өндөр |
| Байр / Premises | 150 м² агуулах | Хүлээн авах, карантин, оношилгоо, хадгалах бүс |

Тоо бүр нь [budget-lines.csv](budget-lines.csv) файлд мөр бүрээр бичигдсэн. Нэг тоо өөрчлөхөд CSV-г засаад `python3 budget/build_budget.py` ажиллуулбал энэ хуудас дахин бодогдоно.

## Нэгтгэл (Монгол)

| **№** | **Төсвийн бүлэг** | **Сая ₮** | **USD** | **Хувь** |
|---|---|---:|---:|---:|
| 1 | Суурь судалгаа, техник-эдийн засгийн нарийвчилсан үнэлгээ | 45.0 | 12,500 | 3.5% |
| 2 | Зураг төсөл, зөвшөөрөл, хууль/аюулгүй ажиллагааны зөвлөгөө | 56.0 | 15,556 | 4.3% |
| 3 | Байр, засвар, инженерийн дэд бүтэц | 149.2 | 41,458 | 11.6% |
| 4 | Аюулгүй хадгалалт, галын ба хяналтын систем | 124.8 | 34,667 | 9.7% |
| 5 | Оношилгоо, хэмжилтийн тоног төхөөрөмж | 129.2 | 35,889 | 10.0% |
| 6 | IT, QR, өгөгдлийн сан, кибер хамгаалалт | 50.2 | 13,944 | 3.9% |
| 7 | PPE, савлагаа, тээвэрлэлт, хэрэглэгдэхүүн | 76.0 | 21,111 | 5.9% |
| 8 | Хүний нөөц, сургалт, мэргэжлийн үйлчилгээ | 474.4 | 131,785 | 36.8% |
| 9 | Харилцаа, оролцогч тал, материал | 25.0 | 6,944 | 1.9% |
| 10 | Хяналт-шинжилгээ, аудит, даатгал | 42.0 | 11,667 | 3.3% |
| 11 | Нөөц зардал (10%) | 117.2 | 32,552 | 9.1% |
| | **НИЙТ** | **1,289.1** | **358,073** | 100% |

## Summary (English)

| **No.** | **Budget Category** | **MNT million** | **USD** | **Share** |
|---|---|---:|---:|---:|
| 1 | Baseline research, detailed technical-economic assessment | 45.0 | 12,500 | 3.5% |
| 2 | Design, permitting, legal/safety consulting | 56.0 | 15,556 | 4.3% |
| 3 | Facility, renovation, engineering infrastructure | 149.2 | 41,458 | 11.6% |
| 4 | Safe storage, fire and monitoring systems | 124.8 | 34,667 | 9.7% |
| 5 | Diagnostic and measurement equipment | 129.2 | 35,889 | 10.0% |
| 6 | IT, QR, database, cybersecurity | 50.2 | 13,944 | 3.9% |
| 7 | PPE, packaging, transport, consumables | 76.0 | 21,111 | 5.9% |
| 8 | Human resources, training, professional services | 474.4 | 131,785 | 36.8% |
| 9 | Communications, stakeholder engagement, materials | 25.0 | 6,944 | 1.9% |
| 10 | Monitoring, audit, insurance | 42.0 | 11,667 | 3.3% |
| 11 | Contingency (10%) | 117.2 | 32,552 | 9.1% |
| | **TOTAL** | **1,289.1** | **358,073** | 100% |

## Зардлыг бууруулах боломж / Ways to reduce the cost

- Байрыг түнш байгууллага (их сургууль, хог хаягдлын оператор) мөнгөн бус хувь нэмрээр өгвөл ≈ 56 сая ₮ хэмнэнэ.
- Battery cycler-ийг их сургуулийн лабораторитой хамтран ашиглавал ≈ 90 сая ₮ хэмнэнэ.
- Тоног төхөөрөмжийн нийлүүлэгчээс in-kind дэмжлэг (сургалт, калибровк) авах.
- Импортлогчид EPR-д бэлтгэх хамтын санхүүжилтээр тээвэр, савлагааны зардлыг хуваах.

## Дэлгэрэнгүй / Line items (MN)

### 1. Суурь судалгаа, техник-эдийн засгийн нарийвчилсан үнэлгээ

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Техник-эдийн засгийн нарийвчилсан үнэлгээний зөвлөх | гэрээ | 1 | 30,000,000 | 30.0 | Үндэсний зөвлөхийн жишиг үнэ |
| Хээрийн судалгаа: Улаанбаатар; Дархан; Хөвсгөл (унаа; томилолт) | аялал | 3 | 4,000,000 | 12.0 | 3 хүн × 5 өдөр |
| Мэдээлэл худалдан авах; орчуулга | багц | 1 | 3,000,000 | 3.0 | Таамаг |

### 2. Зураг төсөл, зөвшөөрөл, хууль/аюулгүй ажиллагааны зөвлөгөө

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Байрны инженерийн зураг төсөл (агааржуулалт; гал; цахилгаан) | гэрээ | 1 | 25,000,000 | 25.0 | Эрх бүхий зураг төслийн компани |
| Магадлал; зөвшөөрлийн хураамж | багц | 1 | 8,000,000 | 8.0 | Таамаг |
| Байгаль орчны үнэлгээ (ерөнхий/нарийвчилсан) | гэрээ | 1 | 15,000,000 | 15.0 | Хэрэв нарийвчилсан БОНБҮ шаардвал нэмэгдэнэ |
| Хууль; гал түймрийн аюулгүй байдлын зөвлөгөө | гэрээ | 1 | 8,000,000 | 8.0 | Таамаг |

### 3. Байр, засвар, инженерийн дэд бүтэц

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Агуулахын түрээс 150 м² (4–18 сар) | сар | 15 | 3,750,000 | 56.2 | 25 000 ₮/м²/сар |
| Засвар: галд тэсвэртэй хана; шал; асгаралт тогтоох | м² | 150 | 250,000 | 37.5 | Таамаг |
| Агааржуулалт ба утаа соруулах систем | багц | 1 | 18,000,000 | 18.0 | Таамаг |
| Цахилгааны шинэчлэл; газардуулга; ослын гэрэлтүүлэг | багц | 1 | 15,000,000 | 15.0 | Таамаг |
| Халаалт; цахилгаан; ус (4–18 сар) | сар | 15 | 1,500,000 | 22.5 | Өвлийн улирлыг багтаасан |

### 4. Аюулгүй хадгалалт, галын ба хяналтын систем

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Литийн батарейн галд тэсвэртэй хадгалах шүүгээ | ширхэг | 3 | 21,600,000 | 64.8 | ≈ $6 000 (импорт; тээвэр) |
| Карантины сав; галд тэсвэртэй хайрцаг; вермикулит | багц | 1 | 12,000,000 | 12.0 | Таамаг |
| Гал илрүүлэх ба унтраах систем; хий/утаа мэдрэгч | багц | 1 | 30,000,000 | 30.0 | Таамаг |
| Дулааны камер (суурин + гар) | багц | 1 | 10,000,000 | 10.0 | Таамаг |
| CCTV ба нэвтрэх хяналт | багц | 1 | 8,000,000 | 8.0 | Таамаг |

### 5. Оношилгоо, хэмжилтийн тоног төхөөрөмж

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Олон сувагт battery analyzer/cycler (элемент ба модуль) | багц | 1 | 90,000,000 | 90.0 | ≈ $25 000 |
| Тусгаарлалтын эсэргүүцэл хэмжигч | ширхэг | 1 | 5,400,000 | 5.4 | ≈ $1 500 |
| Дотоод эсэргүүцэл хэмжигч | ширхэг | 1 | 10,800,000 | 10.8 | ≈ $3 000 |
| CAT IV мультиметр; гүйдлийн хавчаар | багц | 1 | 4,000,000 | 4.0 | Таамаг |
| CAN/BMS интерфейс ба програм | багц | 1 | 7,000,000 | 7.0 | Таамаг |
| Платформ жин; өргөх/зөөх тэрэг | багц | 1 | 6,000,000 | 6.0 | Таамаг |
| Калибровк ба засвар үйлчилгээ | багц | 1 | 6,000,000 | 6.0 | Таамаг |

### 6. IT, QR, өгөгдлийн сан, кибер хамгаалалт

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Компьютер | ширхэг | 4 | 3,500,000 | 14.0 | Таамаг |
| QR шошгоны принтер; сканнер | багц | 1 | 4,000,000 | 4.0 | Таамаг |
| Хостинг ба нөөцлөлт | сар | 18 | 400,000 | 7.2 | Таамаг |
| MCBI-EPR-system-ийг лабораторитой холбох хөгжүүлэлт | гэрээ | 1 | 20,000,000 | 20.0 | Таамаг |
| Кибер аюулгүй байдлын аудит | гэрээ | 1 | 5,000,000 | 5.0 | Таамаг |

### 7. PPE, савлагаа, тээвэрлэлт, хэрэглэгдэхүүн

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| PPE: тусгаарлагч бээлий; нүүрний хаалт; нумын хамгаалалт; амьсгалын хамгаалалт | хүн | 8 | 1,875,000 | 15.0 | 8 хүн |
| Гэмтэлтэй литийн батарейн UN баталгаат савлагаа | багц | 1 | 15,000,000 | 15.0 | ADR P908/P911 |
| Цуглуулах цэгээс тээвэрлэх (зөвшөөрөлтэй тээвэрлэгч) | багц | 1 | 25,000,000 | 25.0 | 3–5 цэг; 8 сар |
| C ангиллын батарейг зөвшөөрөлтэй операторт шилжүүлэх төлбөр | багц | 1 | 15,000,000 | 15.0 | Таамаг |
| Хэрэглэгдэхүүн | багц | 1 | 6,000,000 | 6.0 | Таамаг |

### 8. Хүний нөөц, сургалт, мэргэжлийн үйлчилгээ

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Төслийн захирал (50%) | хүн-сар | 9 | 5,000,000 | 45.0 | 18 сар × 50% |
| Төслийн менежер | хүн-сар | 18 | 4,000,000 | 72.0 | Таамаг |
| Техникийн ахлагч (батарей/цахилгааны инженер) | хүн-сар | 16 | 5,000,000 | 80.0 | Таамаг |
| ХАБЭА/байгаль орчны ажилтан | хүн-сар | 15 | 3,500,000 | 52.5 | Таамаг |
| Өгөгдөл ба мөрдөх системийн ажилтан | хүн-сар | 15 | 3,500,000 | 52.5 | Таамаг |
| Оператор/техникч (2 хүн) | хүн-сар | 22 | 2,800,000 | 61.6 | 2 × 11 сар |
| Санхүү/худалдан авалт (50%) | хүн-сар | 9 | 3,000,000 | 27.0 | 18 сар × 50% |
| Ажил олгогчийн нийгмийн даатгал (≈12.5%) | % | 12.5 | 3,906,000 | 48.8 | Цалингийн дүнгээс автоматаар |
| Сургалт; ослын дадлага; гадны гэрчилгээ | багц | 1 | 15,000,000 | 15.0 | Таамаг |
| Олон улсын шинжээчийн зайн дэмжлэг | гэрээ | 1 | 20,000,000 | 20.0 | Таамаг |

### 9. Харилцаа, оролцогч тал, материал

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Оролцогч талын семинар | удаа | 4 | 3,000,000 | 12.0 | Таамаг |
| Мэдээлэл түгээх материал; цуглуулах цэгийн тэмдэг | багц | 1 | 8,000,000 | 8.0 | Таамаг |
| Орчуулга; хэвлэл | багц | 1 | 5,000,000 | 5.0 | Таамаг |

### 10. Хяналт-шинжилгээ, аудит, даатгал

| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |
|---|---|---:|---:|---:|---|
| Дунд хугацааны ба эцсийн хөндлөнгийн үнэлгээ | гэрээ | 1 | 20,000,000 | 20.0 | Таамаг |
| Санхүүгийн аудит | гэрээ | 1 | 10,000,000 | 10.0 | Таамаг |
| Даатгал: эд хөрөнгө ба хариуцлага (15 сар) | сар | 15 | 800,000 | 12.0 | Таамаг |

## Line items (EN)

### 1. Baseline research, detailed technical-economic assessment

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Techno-economic feasibility consultant | contract | 1 | 30,000,000 | 30.0 | National consultant benchmark |
| Field survey: Ulaanbaatar; Darkhan; Khövsgöl (travel; per diem) | trip | 3 | 4,000,000 | 12.0 | 3 people × 5 days |
| Data purchase; translation | lot | 1 | 3,000,000 | 3.0 | Assumption |

### 2. Design, permitting, legal/safety consulting

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Engineering design (ventilation; fire; electrical) | contract | 1 | 25,000,000 | 25.0 | Licensed design company |
| Design review; permit fees | lot | 1 | 8,000,000 | 8.0 | Assumption |
| Environmental impact assessment | contract | 1 | 15,000,000 | 15.0 | Higher if a detailed EIA is required |
| Legal and fire-safety advice | contract | 1 | 8,000,000 | 8.0 | Assumption |

### 3. Facility, renovation, engineering infrastructure

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Warehouse lease 150 m² (months 4–18) | month | 15 | 3,750,000 | 56.2 | 25 000 MNT/m²/month |
| Renovation: fire separation; floor; spill containment | m² | 150 | 250,000 | 37.5 | Assumption |
| Ventilation and exhaust | lot | 1 | 18,000,000 | 18.0 | Assumption |
| Electrical upgrade; grounding; emergency lighting | lot | 1 | 15,000,000 | 15.0 | Assumption |
| Heating; electricity; water (months 4–18) | month | 15 | 1,500,000 | 22.5 | Includes winter heating |

### 4. Safe storage, fire and monitoring systems

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Fire-rated lithium battery storage cabinet | unit | 3 | 21,600,000 | 64.8 | ≈ $6 000 incl. import and freight |
| Quarantine bins; fire-resistant containers; vermiculite | lot | 1 | 12,000,000 | 12.0 | Assumption |
| Fire detection and suppression; gas/smoke detectors | lot | 1 | 30,000,000 | 30.0 | Assumption |
| Thermal cameras (fixed + handheld) | lot | 1 | 10,000,000 | 10.0 | Assumption |
| CCTV and access control | lot | 1 | 8,000,000 | 8.0 | Assumption |

### 5. Diagnostic and measurement equipment

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Multi-channel battery analyzer/cycler (cell and module) | lot | 1 | 90,000,000 | 90.0 | ≈ $25 000 |
| Insulation resistance tester | unit | 1 | 5,400,000 | 5.4 | ≈ $1 500 |
| Internal resistance tester | unit | 1 | 10,800,000 | 10.8 | ≈ $3 000 |
| CAT IV multimeters; current clamps | lot | 1 | 4,000,000 | 4.0 | Assumption |
| CAN/BMS interface and software | lot | 1 | 7,000,000 | 7.0 | Assumption |
| Platform scale; lifting/handling cart | lot | 1 | 6,000,000 | 6.0 | Assumption |
| Calibration and maintenance | lot | 1 | 6,000,000 | 6.0 | Assumption |

### 6. IT, QR, database, cybersecurity

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Computers | unit | 4 | 3,500,000 | 14.0 | Assumption |
| QR label printers; scanners | lot | 1 | 4,000,000 | 4.0 | Assumption |
| Hosting and backup | month | 18 | 400,000 | 7.2 | Assumption |
| Integrating MCBI-EPR-system with the lab | contract | 1 | 20,000,000 | 20.0 | Assumption |
| Cybersecurity audit | contract | 1 | 5,000,000 | 5.0 | Assumption |

### 7. PPE, packaging, transport, consumables

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| PPE: insulating gloves; face shields; arc-flash; respirators | person | 8 | 1,875,000 | 15.0 | 8 people |
| UN-certified packaging for damaged lithium batteries | lot | 1 | 15,000,000 | 15.0 | ADR P908/P911 |
| Transport from collection points (licensed carrier) | lot | 1 | 25,000,000 | 25.0 | 3–5 points; 8 months |
| Fees for handing class C batteries to licensed operator | lot | 1 | 15,000,000 | 15.0 | Assumption |
| Consumables | lot | 1 | 6,000,000 | 6.0 | Assumption |

### 8. Human resources, training, professional services

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Project director (50%) | person-month | 9 | 5,000,000 | 45.0 | 18 months × 50% |
| Project manager | person-month | 18 | 4,000,000 | 72.0 | Assumption |
| Technical lead (battery/electrical engineer) | person-month | 16 | 5,000,000 | 80.0 | Assumption |
| HSE/environment officer | person-month | 15 | 3,500,000 | 52.5 | Assumption |
| Data and traceability officer | person-month | 15 | 3,500,000 | 52.5 | Assumption |
| Operators/technicians (2 people) | person-month | 22 | 2,800,000 | 61.6 | 2 × 11 months |
| Finance/procurement (50%) | person-month | 9 | 3,000,000 | 27.0 | 18 months × 50% |
| Employer social insurance (≈12.5%) | % | 12.5 | 3,906,000 | 48.8 | Calculated from salaries |
| Training; emergency drills; external certification | lot | 1 | 15,000,000 | 15.0 | Assumption |
| International expert remote support | contract | 1 | 20,000,000 | 20.0 | Assumption |

### 9. Communications, stakeholder engagement, materials

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Stakeholder workshops | event | 4 | 3,000,000 | 12.0 | Assumption |
| Awareness materials; collection-point signage | lot | 1 | 8,000,000 | 8.0 | Assumption |
| Translation; printing | lot | 1 | 5,000,000 | 5.0 | Assumption |

### 10. Monitoring, audit, insurance

| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |
|---|---|---:|---:|---:|---|
| Mid-term and final external evaluation | contract | 1 | 20,000,000 | 20.0 | Assumption |
| Financial audit | contract | 1 | 10,000,000 | 10.0 | Assumption |
| Insurance: property and liability (15 months) | month | 15 | 800,000 | 12.0 | Assumption |

---
*Эх сурвалж: цалингийн дундаж — ҮСХ (wagecentre.com-оор дамжуулан); ханш — зах зээлийн ханш, 2026-12. Тоног төхөөрөмжийн үнэ нь олон улсын жишиг үнэ бөгөөд гурван үнийн саналаар баталгаажуулна.*
