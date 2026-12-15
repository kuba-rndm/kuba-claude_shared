---
zdroj: https://developers.cloudflare.com/dmarc-management, https://blog.cloudflare.com/dmarc-management-ga, https://developers.cloudflare.com/dmarc-management/security-records/
jistota: střední
aktualizovano: 2026-12-06
---
# Cloudflare DMARC Management

- Co: zdarma v Cloudflare (Email > DMARC Management), průvodce založí DMARC záznam a sbírá DMARC reporty, ukáže, kdo posílá maily za doménu. [důkaz: dokumentace a blog Cloudflare]
- Omezení: jen hlavní doména (`(osobní web)`, ne subdomény); SPF neupraví, když v zóně vede CNAME na cizí doménu. [důkaz]
- Nejasné: jestli jde bez přesunu DNS na Cloudflare. Rešerše to nepotvrdila, počítej s tím, že zóna musí být na Cloudflare. [hypotéza]
- Nic neinstalováno; nedělní učení večerního správce.
