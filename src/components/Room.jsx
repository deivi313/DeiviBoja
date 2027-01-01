import { useEffect, useRef, useState } from 'react'
import RoomScene from './RoomScene.jsx'
import CornerScene from './CornerScene.jsx'
import './Room.css'

/**
 * The room is a 1280 x 720 stage with a 640 x 648 panel, scaled as one to fit the window.
 * Below that size the scene keeps shrinking but the text doesn't: the panel scrolls instead.
 * Projects gets a wider panel on computers, so three of them fit in a row.
 */
function fit(vw, vh, roomy) {
  const u = Math.round
  if (vh > vw) {
    // Upright screens: a taller room. On phones the panel fills it, on tablets some wall stays in view.
    const px = vw / 320
    const rows = 180 + Math.ceil(Math.max(0, vh / px - 180) / 16) * 16
    const zoom = Math.max(1, vw / 900)
    const width = Math.min(640 * zoom, vw - 24)
    const height = vw < 600 ? vh - 24 : Math.min(800 * zoom, vh - 24)
    return {
      rows,
      scene: { left: 0, top: 0, width: vw, height: rows * px },
      place: { left: u((vw - width) / 2), top: u((vh - height) / 2), width: u(width), height: u(height) },
      zoom,
    }
  }
  const s = Math.min(vw / 1280, vh / 720)
  if (roomy && vw >= 900 && vh >= 480) {
    const px = 4 * s
    const cols = Math.ceil(vw / px)
    const rows = Math.ceil(vh / px)
    const width = Math.max(1064 * s, Math.min(1064, vw - 140))
    const height = Math.max(648 * s, Math.min(648, vh - 24))
    return {
      wide: true,
      cols,
      rows,
      scene: { left: 0, top: 0, width: cols * px, height: rows * px },
      place: { left: u((vw - width) / 2), top: u((vh - height) / 2), width: u(width), height: u(height) },
      zoom: Math.max(1, s),
    }
  }
  const width = Math.max(640 * s, Math.min(520, vw - 24))
  const height = Math.max(648 * s, Math.min(480, vh - 24))
  return {
    rows: 180,
    scene: { left: (vw - 1280 * s) / 2, top: (vh - 720 * s) / 2, width: 1280 * s, height: 720 * s },
    place: { left: u((vw - width) / 2), top: u((vh - height) / 2), width: u(width), height: u(height) },
    zoom: Math.max(1, s),
  }
}

/** Full-screen interior. A native dialog, so focus stays inside and Escape leaves. */
export default function Room({ place, onLeave, children }) {
  const dialog = useRef(null)
  const body = useRef(null)
  const [up, setUp] = useState(false)
  const roomy = place.id === 'projects'
  const [size, setSize] = useState(() => fit(window.innerWidth, window.innerHeight, roomy))

  useEffect(() => {
    const d = dialog.current
    if (!d.open) d.showModal()
    body.current.focus({ preventScroll: true })
    return () => d.close()
  }, [])

  // Opening a room is the heavy moment. Let it reach the screen first, so the panel's rise has every frame to itself.
  useEffect(() => {
    let raf = requestAnimationFrame(() => { raf = requestAnimationFrame(() => setUp(true)) })
    return () => cancelAnimationFrame(raf)
  }, [])

  useEffect(() => {
    const resize = () => setSize(fit(window.innerWidth, window.innerHeight, roomy))
    resize()
    window.addEventListener('resize', resize)
    return () => window.removeEventListener('resize', resize)
  }, [roomy])

  return (
    <dialog
      ref={dialog}
      className="room"
      aria-labelledby="room-title"
      onCancel={(e) => { e.preventDefault(); onLeave() }}
      onMouseDown={(e) => { if (e.target === e.currentTarget) onLeave() }}
    >
      {size.wide
        ? <CornerScene cols={size.cols} rows={size.rows} style={size.scene} />
        : <RoomScene rows={size.rows} style={size.scene} />}
      <div className="panel-place" style={size.place}>
        <div className={`panel${size.wide ? ' panel-wide' : ''}${up ? ' up' : ''}`} style={{ zoom: size.zoom }}>
          {['tl', 'tr', 'bl', 'br'].map((c) => <span key={c} className={`bolt bolt-${c}`} aria-hidden="true" />)}
          <header className="panel-head">
            <h2 className="panel-title" id="room-title">{place.title}</h2>
            <button type="button" className="close" aria-label="Close room" onClick={onLeave}>
              <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M3 3L15 15M15 3L3 15" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="square" /></svg>
            </button>
          </header>
          <div className="panel-body" ref={body} tabIndex={-1}>{children}</div>
          <div className="actions">
            <button type="button" className="btn" onClick={onLeave}>Back to village</button>
          </div>
        </div>
      </div>
    </dialog>
  )
}
