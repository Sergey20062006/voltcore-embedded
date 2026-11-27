# Єдина бренд-система та наскрізна легенда (Single Source of Truth)

Цей документ фіксує незмінні реквізити, контакти, дизайн-токени та сюжетну лінію для всіх **10 етапів** другої атестації з курсу *Інженерія програмного забезпечення вбудованих систем*. Усі артефакти (сайт, презентація, постер, візитки, листи, чати, Proposal, Architecture Description і Jira) використовують ці дані 1-в-1.

---

## 1. Ідентифікація нашої компанії
- **Комерційна назва:** `VoltCore Embedded`
- **Юридичні особи:** `ТОВ «ВольтКор Ембеддед»` (Україна, R&D Lab) / `VoltCore Embedded Sp. z o.o.` (Польща, EU Contracting & Component Logistics Hub)
- **Позиціонування:** Turnkey Safety-Critical Embedded R&D — Системи керування батареями (Smart BMS 48V–800V), силова електроніка та промислові CAN FD / Edge-контролери (IEC 61508 SIL 2, ISO 13849 PL d, IEC 62619).
- **Модель ІТ-бізнесу (Лекція 01):** Сервісна інженерна R&D-компанія (*B2B Engineering Services*) з власними відкритими для кастомізації референс-платформами (`VC-BMS48 Reference Core`, `VC-Edge Gateway SOM`), що прискорюють фазу PoC на 40% із повною передачею кастомного Foreground IP замовникові.

---

## 2. Єдині корпоративні контакти (Ідентичні на всіх носіях — п. 2 чек-листа)
- **Публічний вебсайт компанії (One-Pager на GitHub Pages):** `https://sergey20062006.github.io/voltcore-embedded/company-site/`
- **Головний навігаційний портал 2-ї атестації:** `https://sergey20062006.github.io/voltcore-embedded/`
- **Загальний інженерний та пресейл-контакт (Lead -> HubSpot CRM):** `contact@voltcore-embedded.io`
- **Персональні робочі контакти ключових ролей:**
  - `s.ivanchenko@voltcore-embedded.io` — **Іванченко Сергій Тарасович** (*Co-Founder & Engagement Lead*)
  - `d.bondarenko@voltcore-embedded.io` — **Дмитро Бондаренко** (*Principal System Architect & FuSa Lead*)
  - `o.kovalchuk@voltcore-embedded.io` — **Олена Ковальчук** (*Delivery Manager, PMP*)
  - `m.savchenko@voltcore-embedded.io` — **Марія Савченко** (*Operations, Finance & Travel Coordinator*)
- **Телефони (прямі робочі лінії + WhatsApp / Signal):**
  - UA R&D Lab: `+380 44 390 47 21`
  - EU Desk: `+48 71 880 84 19`
- **Фізичні адреси:**
  - **Kyiv R&D & HIL Lab:** `вул. Політехнічна, 14Б, корп. B, Київ, 03056, Україна`
  - **EU Representation & Logistics Hub:** `ul. Legnicka 55, 54-203 Wrocław, Poland`
- **LinkedIn:** `linkedin.com/company/voltcore-embedded`

---

## 3. Дизайн-система (Візуальний код)
- **Кольорова палітра:**
  - `Deep Slate` (`#0B1120`) та `Navy Surface` (`#0F172A` / `#1E293B`) — базове інженерне тло
  - `Volt Cyan` (`#06B6D4`) — головний акцент (цифрові шини, телеметрія, навігація)
  - `Industrial Amber` (`#F59E0B`) — акцент силової електроніки, високої напруги та контрольних точок (Gates)
  - `Safety Emerald` (`#10B981`) — верифікація, проходження V&V та безпека (FuSa)
- **Шрифти:** `Inter` (основний інтерфейсний і презентаційний гротеск) + `JetBrains Mono` (технічні параметри, стандарти, коди задач, кошториси).
- **Логотип:** мікросхема в корпусі QFN з внутрішнім кристалом, імпульсом `V` та сигнальною точкою (`assets/brand/logo-dark.svg`, `assets/brand/logo-icon.svg`).

---

## 4. Наскрізний клієнтський кейс (Етапи 5 -> 10)
- **Виставка 2027 року (Етап 5–6):** **embedded world 2027** — *16–18 березня 2027*, Exhibition Centre Nuremberg (NürnbergMesse), Нюрнберг, Німеччина (`https://www.embedded-world.de`), Стенд `Hall 4 · Booth 4-518b (SME Power & Safety Pavilion)`.
- **Клієнт (Етап 7–10):** **NordLift Robotics GmbH** (Гамбург, Німеччина) — виробник автономних складських мобільних роботів-навантажувачів (AMR/AGV до 1.5 т) для морозильних та охолоджуваних логістичних терміналів (`-25 °C ... +40 °C`).
- **Команда з боку клієнта:**
  - `Dr. Markus Weber` — Head of Mechatronics & Embedded Platform (знайомство біля нашого стенду в Нюрнберзі 17.03.2027)
  - `Hannah Lindner` — VP of Engineering & Procurement (комерційні умови, NDA, контракт, IP)
  - `Lukas Hahn` — Lead Functional Safety Engineer (експертна зустріч, HARA, критерії приймання PoC)
- **Інженерна задача (`Проєкт NL-BMS48`):** розробка кастомного морозостійкого модуля керування батареєю **48V / 120Ah LiFePO4 Smart BMS & Power Distribution Controller** з активним контуром передпідігріву комірок при від’ємних температурах, гальванічно ізольованим інтерфейсом **CAN FD (500 kbps / 2 Mbps)**, незалежним апаратним трактом аварійного розмикання контакторів (**ISO 13849-1 PL d / IEC 62619**) та автоматизованим HIL-стендом верифікації.
