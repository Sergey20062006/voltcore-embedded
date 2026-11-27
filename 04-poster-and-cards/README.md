# Етап 4. Виставковий постер, візитки, vCard та QR-код — VoltCore Embedded

- **Оглядова сторінка Етапу 4:** `04-poster-and-cards/index.html`
- **Відповідність курсу:** Лекція 07 (*Підготовка компанії до виставки — постер, фізичні та цифрові візитки, справні контакти*), Лекція 08 (*Аудит узгодженості артефактів*), пункт 2 чек-листа Лекції 17.

## Склад артефактів
1. **Roll-up постер (`850 × 2000 мм`):** [poster.html](poster.html) — адаптований макет із логотипом, ключовим офером, схемою `VC-BMS48`, 3 верифікованими метриками, 4 фазами з Gates, повідомленням `100% Foreground IP is yours`, великим QR-кодом і банером стенду `Hall 4 · Booth 4-518b`.
2. **Двосторонні візитки (`85 × 55 мм`):** [business-cards.html](business-cards.html) — для **Іванченка Сергія Тарасовича** (*Co-Founder & Engagement Lead*) і **Дмитра Бондаренка** (*Principal System Architect & FuSa Lead*), готові до друку на аркуші A4 з обрізними рамками.
3. **Цифрові візитки (vCard 3.0, UTF-8, CRLF):** [serhii-ivanchenko.vcf](serhii-ivanchenko.vcf) та [dmytro-bondarenko.vcf](dmytro-bondarenko.vcf).
4. **Перевірений QR-код:** [qr-company-site.svg](qr-company-site.svg) та [qr-company-site.png](qr-company-site.png), згенерований скриптом [tools/generate_qr.py](tools/generate_qr.py) та декодований через `zxing-cpp` на точний URL `https://sergey20062006.github.io/voltcore-embedded/company-site/`.
