import village from '../village.json'

// Art pixels are whole device pixels where possible, so the picture stays crisp.
function snap(size, dpr) {
  const d = size * dpr
  return (d >= 3 ? Math.floor(d + 0.02) : Math.floor(d * 2 + 0.02) / 2) / dpr
}

/** Picks the wide village or the tall street and works out scale and crop. */
export function getLayout(vw, vh, dpr = 1) {
  const wide = village.wide
  const [cx, cy, cw, ch] = wide.core
  const s = snap(Math.min(vw / cw, vh / ch), dpr)
  const fits = vw >= 760 && vh >= 470 && vh / s <= wide.h && vw / s <= wide.w
  if (fits) {
    const w = Math.ceil(vw / s)
    const h = Math.ceil(vh / s)
    const ox = Math.round(cx - (w - cw) / 2)
    const oy = Math.max(0, Math.min(wide.h - h, Math.round(cy - (h - ch) * 0.58)))
    return { kind: 'wide', scene: wide, s, w, h, ox: Math.max(0, Math.min(wide.w - w, ox)), oy }
  }
  const tall = village.tall
  const [tx, ty, tw, th] = tall.core
  const want = Math.min(330, Math.max(208, vw / 1.8))
  let d = Math.max(0.5, Math.round((vw / want) * dpr * 2) / 2)
  while (vw / (d / dpr) < tw + 2 && d > 0.5) d -= 0.5
  while (vw / (d / dpr) > tall.w) d += 0.5
  const ts = d / dpr
  const w = Math.ceil(vw / ts)
  const top = ty - 34
  const h = Math.min(tall.h - top, Math.max(Math.ceil(vh / ts), th + 50))
  return { kind: 'tall', scene: tall, s: ts, w, h, ox: Math.max(0, Math.round(tx - (w - tw) / 2)), oy: top }
}
