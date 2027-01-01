import { useRef, useState } from 'react'
import { projects } from '../data/content.js'

function Links({ p }) {
  return (
    <>
      {p.live && <a className="btn" href={p.live} target="_blank" rel="noreferrer">Visit website<span className="sr-only"> {p.name} (opens in a new tab)</span></a>}
      {p.code && <a className="btn quiet" href={p.code} target="_blank" rel="noreferrer">See the code<span className="sr-only"> of {p.name} (opens in a new tab)</span></a>}
    </>
  )
}

export default function Projects() {
  const [open, setOpen] = useState(null)
  const cases = useRef({})

  const toggle = (id) => {
    const next = open === id ? null : id
    setOpen(next)
    // The opened project moves to the top of the list, so bring the list back up with it.
    if (next) requestAnimationFrame(() => cases.current[id]?.closest('.panel-body').scrollTo({ top: 0 }))
  }

  return (
    <ul className="cases">
      {projects.map((p) => {
        const on = open === p.id
        return (
          <li key={p.id} className={on ? 'case on' : 'case'} ref={(el) => { cases.current[p.id] = el }}>
            <img className="cover" src={p.cover} width="168" height="96" alt="" onClick={() => toggle(p.id)} />
            <div className="case-text">
              <h3>{p.name}</h3>
              <p>{p.summary}</p>
              {on && <p className="soft">{p.team}</p>}
              <div className="row">
                <button type="button" className="btn quiet" aria-expanded={on} onClick={() => toggle(p.id)}>
                  {on ? 'Close' : 'Look closer'}<span className="sr-only"> {on ? '' : 'at '}{p.name}</span>
                </button>
                <Links p={p} />
              </div>
            </div>
            {on && (
              <div className="case-more">
                <figure>
                  <img src={p.shot} width="1200" height="675" alt={p.shotAlt} loading="lazy" decoding="async" />
                  {p.shotNote && <figcaption>{p.shotNote}</figcaption>}
                </figure>
                <div>
                  <h4>What it does</h4>
                  <ul className="points">{p.work.map((w) => <li key={w}>{w}</li>)}</ul>
                  <h4>Built with</h4>
                  <ul className="chips">{p.tech.map((t) => <li key={t}>{t}</li>)}</ul>
                </div>
              </div>
            )}
          </li>
        )
      })}
    </ul>
  )
}
