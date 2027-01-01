import { useImperativeHandle, useRef } from 'react'

const MS = 300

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
      const paint = (q) => {
        const r = far * q * q
        g.fillStyle = '#05060c'
        g.fillRect(0, 0, cols, rows)
        for (let yy = 0; yy < rows; yy++) {
          const half = Math.sqrt(Math.max(0, r * r - (yy + 0.5 - cy) ** 2))
          if (half > 0) g.clearRect(Math.round(cx - half), yy, Math.round(half * 2), 1)
        }
      }
      const at = (i) => paint(way === 'close' ? 1 - i : i)
      at(0)
      await new Promise((done) => {
        // The clock starts on the second frame, so work that began with the wipe can't eat its first steps.
        let frame = 0
        let t0 = 0
        const step = (now) => {
          if (frame++ < 2) t0 = now
          const i = Math.min(1, (now - t0) / MS)
          at(i)
          if (i < 1) requestAnimationFrame(step)
          else done()
        }
        requestAnimationFrame(step)
      })
      if (way === 'open') c.hidden = true
    },
    clear() {
      canvas.current.hidden = true
    },
  }), [])

  return <canvas ref={canvas} className="iris" hidden aria-hidden="true" />
}
