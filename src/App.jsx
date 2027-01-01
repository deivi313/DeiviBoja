import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from 'react'
import Village from './components/Village.jsx'
import Iris from './components/Iris.jsx'
import Room from './components/Room.jsx'
import Projects from './rooms/Projects.jsx'
import Skills from './rooms/Skills.jsx'
import Experience from './rooms/Experience.jsx'
import About from './rooms/About.jsx'
import Cv from './rooms/Cv.jsx'
import Contact from './rooms/Contact.jsx'
import { me, places, projects } from './data/content.js'

const ROOMS = { projects: Projects, skills: Skills, experience: Experience, about: About, cv: Cv, contact: Contact }

const motion = window.matchMedia('(prefers-reduced-motion: reduce)')
const watchMotion = (fn) => {
  motion.addEventListener('change', fn)
  return () => motion.removeEventListener('change', fn)
}
const fromHash = () => {
  const id = window.location.hash.slice(1)
  return places.some((p) => p.id === id) ? id : null
}

export default function App() {
  const [open, setOpen] = useState(fromHash)
  const [menu, setMenu] = useState(false)
  const still = useSyncExternalStore(watchMotion, () => motion.matches)
  const village = useRef(null)
  const iris = useRef(null)
  const busy = useRef(false)
  const pushed = useRef(false)
  const shown = useRef(open)
  const back = useRef(null)

  const show = useCallback((id) => {
    shown.current = id
    setOpen(id)
  }, [])

  const enter = useCallback(async (id, { walk = true, from = null } = {}) => {
    if (busy.current || shown.current) return
    busy.current = true
    back.current = from
    setMenu(false)
    if (!still) {
      if (walk) await village.current.walk(id)
      await iris.current.run('close', village.current.door(id))
    }
    window.history.pushState({ room: id }, '', `#${id}`)
    pushed.current = true
    show(id)
    busy.current = false
  }, [show, still])

  // Leaving always goes through the address bar, so the back button works too.
  const leave = useCallback(() => {
    if (busy.current || !shown.current) return
    if (pushed.current) window.history.back()
    else {
      window.history.replaceState(null, '', window.location.pathname + window.location.search)
      window.dispatchEvent(new PopStateEvent('popstate'))
    }
  }, [])

  useEffect(() => {
    const sync = async () => {
      const next = fromHash()
      const old = shown.current
      if (next === old) return
      if (next) {
        pushed.current = Boolean(window.history.state?.room)
        iris.current.clear()
        show(next)
        return
      }
      pushed.current = false
      show(null)
      village.current.home()
      if (!still) {
        busy.current = true
        await iris.current.run('open', village.current.door(old))
        busy.current = false
      } else iris.current.clear()
    }
    window.addEventListener('popstate', sync)
    return () => window.removeEventListener('popstate', sync)
  }, [show, still])

  // Once the room is gone, put focus back on whatever opened it.
  const last = useRef(open)
  useEffect(() => {
    const old = last.current
    last.current = open
    if (open || !old) return
    if (back.current?.checkVisibility()) back.current.focus({ preventScroll: true })
    else village.current.focus(old)
  }, [open])

  // Fetch the rooms' pictures while the visitor looks at the village, so none arrive while a panel is rising.
  useEffect(() => {
    const t = setTimeout(() => ['/art/portrait.webp', ...projects.map((p) => p.cover)].forEach((src) => { new Image().src = src }), 1200)
    return () => clearTimeout(t)
  }, [])

  const place = places.find((p) => p.id === open)
  const Inside = open && ROOMS[open]

  return (
    <>
      <main>
        <Village ref={village} active={!open} still={still} onEnter={(id) => enter(id)} />
        <div className="title">
          <h1>{me.name}</h1>
          <p>{me.role} in {me.place}.</p>
          <p className="hint">Pick a door to look inside.</p>
        </div>
        <nav className="menu" aria-label="Sections" onKeyDown={(e) => e.key === 'Escape' && setMenu(false)}>
          <button type="button" className="btn menu-toggle" aria-expanded={menu} aria-controls="menu-list" onClick={() => setMenu((m) => !m)}>
            {menu ? 'Close' : 'Menu'}
          </button>
          <ul id="menu-list" className={menu ? 'open' : ''}>
            {places.map((p) => (
              <li key={p.id}>
                <a
                  href={`#${p.id}`}
                  onClick={(e) => {
                    e.preventDefault()
                    enter(p.id, { walk: false, from: e.currentTarget })
                  }}
                >
                  {p.title}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </main>
      <Iris ref={iris} />
      {place && (
        <Room key={open} place={place} onLeave={leave}>
          <Inside />
        </Room>
      )}
    </>
  )
}
