import { useImperativeHandle, useRef } from 'react'

const STEPS = 7
const MS = 42

/** Old-game iris wipe in big square blocks, centred on a door. */
export default function Iris({ ref }) {
  const canvas = useRef(null)

  useImperativeHandle(ref, () => ({
    async run(way, [x, y], block = 14) {
      const c = canvas.current
      const cols = Math.ceil(window.innerWidth / block)
      const rows = Math.ceil(window.innerHeight / block)
      c.width = cols
      c.height = rows
      c.style.width = `${cols * block}px`
      c.style.height = `${rows * block}px`
      c.hidden = false
      const g = c.getContext('2d')
      const cx = x / block
      const cy = y / block
      const far = Math.max(Math.hypot(cx, cy), Math.hypot(cols - cx, cy), Math.hypot(cx, rows - cy), Math.hypot(cols - cx, rows - cy))
      for (let i = 1; i <= STEPS; i++) {
        const q = way === 'close' ? 1 - i / STEPS : i / STEPS
        const r = far * q * q
        g.fillStyle = '#05060c'
        g.fillRect(0, 0, cols, rows)
        for (let yy = 0; yy < rows; yy++) {
          const half = Math.sqrt(Math.max(0, r * r - (yy + 0.5 - cy) ** 2))
          if (half > 0) g.clearRect(Math.round(cx - half), yy, Math.round(half * 2), 1)
        }
        await new Promise((ok) => setTimeout(ok, MS))
      }
      if (way === 'open') c.hidden = true
    },
    clear() {
      canvas.current.hidden = true
    },
  }), [])

  return <canvas ref={canvas} className="iris" hidden aria-hidden="true" />
}
