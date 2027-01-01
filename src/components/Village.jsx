import { useEffect, useImperativeHandle, useLayoutEffect, useRef, useState } from 'react'
import { places } from '../data/content.js'
import { getLayout } from './layout.js'

const FPS = 12
const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
const PERCH = 21 // how far behind him the raven lands
// Back to front, so overlapping buildings pick the nearer one.
const DEPTH = ['about', 'experience', 'projects', 'skills', 'contact', 'cv']

const EXTRAS = ['reaper', 'raven', 'bough-left', 'bough-right', 'brush-left', 'brush-right']

const cache = new Map()
function image(src) {
  if (!cache.has(src)) {
    const img = new Image()
    img.src = src
    cache.set(src, img.decode().then(() => img))
  }
  return cache.get(src)
}

/** Round patch of lamp light with hard dithered bands. */
function makeGlow(r) {
  const c = document.createElement('canvas')
  c.width = c.height = r * 2
  const g = c.getContext('2d')
  const px = g.createImageData(r * 2, r * 2)
  for (let y = 0; y < r * 2; y++) {
    for (let x = 0; x < r * 2; x++) {
      const d = Math.max(0, 1 - Math.hypot(x - r + 0.5, y - r + 0.5) / r)
      const a = Math.floor(d * d * 5 + BAYER[(y % 4) * 4 + (x % 4)] / 16) / 5
      px.data.set([255, 158, 62, a * 255], (y * r * 2 + x) * 4)
    }
  }
  g.putImageData(px, 0, 0)
  return c
}

export default function Village({ ref, active, still, onEnter }) {
  const canvas = useRef(null)
  const buttons = useRef({})
  const world = useRef({ hover: null, hero: null, art: null, draw: () => {} })
  const [layout, setLayout] = useState(() => getLayout(window.innerWidth, window.innerHeight, window.devicePixelRatio))
  const { kind, scene, s, w, h, ox, oy } = layout

  useEffect(() => {
    const fit = () => {
      const vw = document.documentElement.clientWidth
      // Phones change their height while scrolling; only the width matters there.
      setLayout((old) => {
        const next = getLayout(vw, window.innerHeight, window.devicePixelRatio)
        const same = old.kind === next.kind && old.s === next.s && old.w === next.w && (next.kind === 'tall' || old.h === next.h)
        return same ? old : next
      })
    }
    fit()
    window.addEventListener('resize', fit)
    return () => window.removeEventListener('resize', fit)
  }, [])

  useLayoutEffect(() => {
    const x = scene.hero[0]
    const y = scene.hero[1] + (kind === 'wide' ? 11 : 0)
    world.current.hero = { x, y, dir: -1, walk: null, stroll: null, rest: 4 }
    world.current.raven = { x: x + PERCH, y, dir: -1, flying: false }
  }, [scene, kind])

  useEffect(() => {
    let alive = true
    let raf = 0
    let last = 0
    const g = canvas.current.getContext('2d')
    const names = ['sky', 'world', ...DEPTH]
    const files = [...names.map((n) => `/art/${kind}-${n}.webp`), ...EXTRAS.map((n) => `/art/${n}.webp`), '/art/cloud-0.webp', '/art/cloud-1.webp', '/art/cloud-2.webp']
    const glow = makeGlow(26)
    const puffs = []
    const sparks = []
    const moonY = scene.moon[1]
    const clouds = [
      { i: 0, x: scene.moon[0] - 96, y: moonY - 6, v: 1.1 },
      { i: 1, x: scene.moon[0] + 90, y: moonY + 17, v: 1.7 },
      { i: 2, x: scene.moon[0] + 190, y: moonY + 34, v: 0.8 },
      { i: 1, x: scene.moon[0] - 250, y: moonY + 40, v: 1.4 },
      { i: 0, x: scene.moon[0] + 330, y: moonY - 22, v: 1.0 },
    ]

    function draw(t, dt) {
      const art = world.current.art
      if (!art || !alive) return
      const { hero, raven } = world.current
      g.setTransform(1, 0, 0, 1, 0, 0)
      g.fillStyle = '#05060c'
      g.fillRect(0, 0, w, h)
      g.translate(-ox, -oy)
      g.drawImage(art.sky, 0, 0)
      scene.stars.forEach(([x, y], i) => {
        if (Math.sin(t * 1.3 + i * 2.1) > 0.55) {
          g.fillStyle = '#181d30'
          g.fillRect(x - 1, y, 3, 1)
          g.fillRect(x, y - 1, 1, 3)
          g.fillStyle = '#8a94aa'
          g.fillRect(x, y, 1, 1)
        }
      })
      clouds.forEach((c) => {
        const img = art.clouds[c.i]
        c.x += c.v * dt
        if (c.x > scene.w) c.x = -img.width
        g.drawImage(img, Math.round(c.x), c.y)
      })
      // dry land in one piece, water row by row
      const wy = scene.water
      g.drawImage(art.world, 0, 0, scene.w, wy, 0, 0, scene.w, wy)
      for (let y = wy; y < Math.min(scene.h, oy + h); y++) {
        const d = y - wy
        const dx = still ? 0 : Math.round(Math.sin(t * 1.5 + d * 0.62) * (0.7 + d / 26))
        g.drawImage(art.world, 0, y, scene.w, 1, dx, y, scene.w, 1)
      }
      const over = world.current.hover
      if (over) {
        const p = scene.places[over]
        g.drawImage(art[over], p.x, p.y)
      }
      if (!still) {
        g.globalCompositeOperation = 'lighter'
        scene.fx.forEach(([k, x, y], i) => {
          if (k === 'lamp' || k === 'forge') {
            const n = Math.sin(t * (k === 'forge' ? 9 : 5) + i * 1.7) * 0.5 + Math.sin(t * 13 + i * 4.3) * 0.5
            g.globalAlpha = (k === 'forge' ? 0.34 : 0.2) + Math.round(n * 3) * 0.035
            g.drawImage(glow, x - 26, y - 26)
          }
        })
        g.globalAlpha = 1
        g.globalCompositeOperation = 'source-over'
        scene.fx.forEach(([k, x, y]) => {
          if (k === 'smoke' && Math.random() < dt * 1.5) puffs.push({ x: x + Math.random() * 4 - 2, y, a: 0, r: 2 })
          if (k === 'forge' && Math.random() < dt * 5) sparks.push({ x: x + Math.random() * 16 - 8, y: y - 2, a: 0, vx: Math.random() * 6 - 3 })
        })
        for (let i = puffs.length - 1; i >= 0; i--) {
          const p = puffs[i]
          p.a += dt
          if (p.a > 4) { puffs.splice(i, 1); continue }
          const r = [1, 2, 2, 1][Math.floor(p.a)]
          const px = Math.round(p.x + p.a * 3 + Math.sin(p.a * 2) * 1.5)
          const py = Math.round(p.y - p.a * 7)
          g.fillStyle = ['#3d4459', '#323849', '#272c3b', '#1d212e'][Math.floor(p.a)]
          g.fillRect(px - r, py - r + 1, r * 2 + 1, r * 2 - 1)
          g.fillRect(px - r + 1, py - r, r * 2 - 1, r * 2 + 1)
        }
        for (let i = sparks.length - 1; i >= 0; i--) {
          const p = sparks[i]
          p.a += dt
          if (p.a > 0.9) { sparks.splice(i, 1); continue }
          g.fillStyle = p.a < 0.45 ? '#fba843' : '#b9501a'
          g.fillRect(Math.round(p.x + p.vx * p.a), Math.round(p.y - p.a * 20), 1, 1)
        }
      }
      // the reaper: walks to doors when asked, paces a little when left alone
      let f = still || Math.floor(t * 1.4) % 2 ? 0 : 1
      if (hero.walk) {
        const q = Math.min(1, (performance.now() - hero.walk.t0) / hero.walk.ms)
        const { from, to } = hero.walk
        const along = Math.abs(to[0] - from[0])
        const turn = along / (along + Math.abs(to[1] - from[1]) + 0.01)
        hero.x = from[0] + (to[0] - from[0]) * Math.min(1, q / turn || 1)
        hero.y = q > turn ? from[1] + (to[1] - from[1]) * ((q - turn) / (1 - turn)) : from[1]
        hero.dir = to[0] >= from[0] ? 1 : -1
        f = Math.floor(q * hero.walk.ms / 85) % 2 ? 2 : 3
        if (q === 1) { hero.walk.done(); hero.walk = null }
      } else if (!still && dt) {
        if (hero.stroll === null) {
          hero.rest -= dt
          if (hero.rest < 0) {
            const [a, b] = kind === 'wide' ? [-18, 82] : [-6, 14]
            hero.stroll = scene.hero[0] + a + Math.random() * (b - a)
          }
        } else {
          const gap = hero.stroll - hero.x
          const step = Math.min(Math.abs(gap), 15 * dt)
          hero.dir = gap >= 0 ? 1 : -1
          hero.x += hero.dir * step
          f = Math.floor(t * 4) % 2 ? 2 : 3
          if (Math.abs(gap) <= step) { hero.stroll = null; hero.rest = 4 + Math.random() * 6 }
        }
      }
      const hx = Math.round(hero.x)
      const hy = Math.round(hero.y)

      // his raven: takes off when he gets ahead, lands behind him when he stops
      const moving = Boolean(hero.walk) || hero.stroll !== null
      const gapX = hero.x - hero.dir * PERCH - raven.x
      if (!still && !raven.flying && (moving ? Math.abs(gapX) > 9 : Math.abs(gapX) > 3 || raven.y !== hero.y)) raven.flying = true
      let rf = !still && Math.sin(t * 0.9) > 0.55 && Math.floor(t * 3) % 2 ? 1 : 0
      if (raven.flying) {
        const ty = moving ? hero.y - 25 + Math.sin(t * 5) * 2 : hero.y
        const ease = 1 - Math.exp(-dt * (hero.walk ? 9 : 3.2))
        raven.x += gapX * ease
        raven.y += (ty - raven.y) * ease
        if (Math.abs(gapX) > 1) raven.dir = gapX > 0 ? 1 : -1
        rf = [2, 2, 3, 4, 4, 3][Math.floor(t * 12) % 6]
        if (!moving && Math.abs(gapX) < 1.5 && Math.abs(raven.y - hero.y) < 1.5) {
          raven.x = Math.round(raven.x)
          raven.y = hero.y
          raven.dir = hero.dir
          raven.flying = false
          rf = 0
        }
      }
      const sprite = (img, frame, fw, fh, x, y, dir, cx) => {
        g.save()
        g.translate(x, y - fh)
        g.scale(dir, 1)
        g.drawImage(img, frame * fw, 0, fw, fh, -cx, 1, fw, fh)
        g.restore()
      }
      const rx = Math.round(raven.x)
      g.fillStyle = 'rgba(2,3,7,.6)'
      g.fillRect(hx - 8, hy - 1, 17, 2)
      g.fillRect(rx - 4, Math.round(hero.y) - 1, 8, 1)
      // light from his lantern, behind him so he stays black
      g.globalCompositeOperation = 'lighter'
      g.globalAlpha = 0.3
      g.drawImage(glow, hx + hero.dir * 11 - 26, hy - 24 - 26)
      g.globalAlpha = 1
      g.globalCompositeOperation = 'source-over'
      sprite(art.reaper, f, 24, 30, hx, hy, hero.dir, 9)
      sprite(art.raven, rf, 20, 14, rx, Math.round(raven.y), raven.dir, 9)

      // black branches and reeds frame the picture, fixed to the corners of the screen
      const tight = kind === 'tall'
      const inset = tight ? Math.max(0, 150 - Math.round(w * 0.42)) : 0
      g.drawImage(art['bough-left'], ox - inset, oy - (tight ? 14 : 0))
      g.drawImage(art['bough-right'], ox + w - 170 + inset, oy - (tight ? 10 : 0))
      if (oy + h > wy + 18) {
        g.drawImage(art['brush-left'], ox - (tight ? 40 : 0), oy + h - 30)
        g.drawImage(art['brush-right'], ox + w - 140 + (tight ? 50 : 0), oy + h - 32)
      }
      if (over) {
        const p = scene.places[over]
        const bob = still ? 0 : Math.floor(t * 3) % 2
        const ax = Math.max(ox + 6, Math.min(ox + w - 6, p.sign))
        const ay = Math.max(oy + 8, p.y - 9) + bob
        ;['#04050a', '#fba843'].forEach((c, i) => {
          g.fillStyle = c
          for (let r = 0; r < 5 + (i ? 0 : 1); r++) g.fillRect(ax - (4 - r) - (i ? 0 : 1), ay + r - (i ? 0 : 1), (4 - r) * 2 + 1 + (i ? 0 : 2), i ? 1 : 3)
        })
      }
    }

    function loop(now) {
      raf = requestAnimationFrame(loop)
      // The walk to a door is part of opening a room, so it gets every frame. The rest keeps its slow pixel-art pace.
      const { hero, raven } = world.current
      if (!hero?.walk && now - last < 1000 / (raven?.flying ? 30 : FPS)) return
      const dt = Math.min(0.2, (now - last) / 1000)
      last = now
      draw(now / 1000, dt)
    }

    Promise.all(files.map(image)).then((imgs) => {
      if (!alive) return
      const all = [...names, ...EXTRAS]
      const art = { clouds: imgs.slice(all.length) }
      all.forEach((n, i) => { art[n] = imgs[i] })
      world.current.art = art
      world.current.draw = () => draw(performance.now() / 1000, 0)
      draw(0, 0)
      if (active && !still) raf = requestAnimationFrame(loop)
    })
    return () => {
      alive = false
      cancelAnimationFrame(raf)
      world.current.hero?.walk?.done()
    }
  }, [kind, scene, w, h, ox, oy, active, still])

  useImperativeHandle(ref, () => ({
    /** Screen position of a door, for the iris. */
    door(id) {
      const [x, y] = scene.places[id].door
      const box = canvas.current.getBoundingClientRect()
      return [box.left + (x - ox) * s, box.top + (y - 12 - oy) * s]
    },
    /** Walks the reaper to a door. Resolves at once when he can't be seen walking. */
    walk(id) {
      const hero = world.current.hero
      if (kind !== 'wide' || still || !world.current.art) return Promise.resolve()
      const to = scene.places[id].door
      const from = [hero.x, hero.y]
      const ms = Math.min(620, 140 + Math.hypot(to[0] - from[0], to[1] - from[1]) * 3)
      return new Promise((done) => {
        hero.stroll = null
        hero.walk = { from, to, t0: performance.now(), ms, done }
      })
    },
    home() {
      const hero = world.current.hero
      if (kind !== 'wide') return
      hero.y = scene.hero[1] + 11
      hero.rest = 2
      Object.assign(world.current.raven, { x: hero.x - hero.dir * PERCH, y: hero.y, dir: hero.dir, flying: false })
    },
    focus(id) {
      buttons.current[id]?.focus({ preventScroll: true })
    },
  }), [scene, kind, still, ox, oy, s])

  const hover = (id) => {
    if (world.current.hover === id) return
    world.current.hover = id
    if (still) world.current.draw()
  }

  return (
    <div className={`village ${kind}`} style={{ '--px': `${s}px`, height: kind === 'tall' ? h * s : undefined }}>
      <canvas ref={canvas} width={w} height={h} style={{ width: w * s, height: h * s }} aria-hidden="true" />
      <nav aria-label="Village">
        {DEPTH.map((id) => {
          const p = scene.places[id]
          const place = places.find((q) => q.id === id)
          return (
            <button
              key={id}
              ref={(el) => { buttons.current[id] = el }}
              type="button"
              className="door"
              style={{ left: (p.x - ox) * s, top: (p.y - oy) * s, width: p.w * s, height: p.h * s }}
              onPointerEnter={(e) => e.pointerType === 'mouse' && hover(id)}
              onPointerLeave={() => hover(null)}
              onFocus={(e) => e.target.matches(':focus-visible') && hover(id)}
              onBlur={() => hover(null)}
              onClick={() => onEnter(id)}
            >
              <span className="sr-only">{place.title}, {place.building}</span>
            </button>
          )
        })}
      </nav>
    </div>
  )
}
