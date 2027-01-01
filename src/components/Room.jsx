import { useEffect, useRef } from 'react'

/** Full-screen interior. A native dialog, so focus stays inside and Escape leaves. */
export default function Room({ place, onLeave, children }) {
  const dialog = useRef(null)
  const body = useRef(null)

  useEffect(() => {
    const d = dialog.current
    if (!d.open) d.showModal()
    body.current.focus({ preventScroll: true })
    return () => d.close()
  }, [])

  return (
    <dialog
      ref={dialog}
      className="room"
      aria-labelledby="room-title"
      onCancel={(e) => { e.preventDefault(); onLeave() }}
      onMouseDown={(e) => { if (e.target === e.currentTarget) onLeave() }}
    >
      <div className={`window window-${place.id}`}>
        <header>
          <h2 id="room-title">{place.title}</h2>
          <button type="button" className="btn quiet" onClick={onLeave}>Back to village</button>
        </header>
        <div className="window-body" ref={body} tabIndex={-1}>{children}</div>
      </div>
    </dialog>
  )
}
