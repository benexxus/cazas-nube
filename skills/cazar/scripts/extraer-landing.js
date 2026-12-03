// Datos de una landing o checkout en un JSON compacto (~400 tokens contra 3-6 k del texto completo).
// Pegar tal cual en javascript_tool sobre la landing o el checkout (probado con Impultienda).
// Devuelve: precios, páginas, bumps, marca/contacto, si hay testimonios en formato chat y si hay salida a
// WhatsApp / LINE / KakaoTalk. Si «precios» sale vacío, recién ahí leer la página completa.
(() => {
  const t = document.body.innerText, h = document.body.innerHTML, u = a => [...new Set(a || [])];
  return JSON.stringify({
    url: location.href, titulo: document.title,
    precios: u(t.match(/[^\n]{0,30}(?:¥|￥|US\$|R\$|A\$|€|£|CHF|zł)\s?[\d.,]+[^\n]{0,20}/g)).slice(0, 12),
    paginas: u(t.match(/全?[\d,]+\s?(?:ページ|頁|페이지|páginas|pages|Seiten)/g)).slice(0, 4),
    bumps: u(t.match(/[^\n]{0,40}\n?\+\s?(?:¥|￥|US\$|€|R\$)\s?[\d.,]+/g)).slice(0, 8),
    marca: u(t.match(/(?:©|Copyright)[^\n]{0,60}|Instagram[^\n]{0,40}|[\w.+-]+@[\w-]+\.[\w.]+|お問い合わせ[^\n]{0,60}/g)).slice(0, 6),
    testimonios_chat: /既読|읽음|已讀|visto/.test(t),
    mensaje_directo: /wa\.me|api\.whatsapp|line\.me|lin\.ee|pf\.kakao/i.test(h)
  });
})()
