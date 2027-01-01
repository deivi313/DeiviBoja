import { about } from '../data/content.js'

export default function About() {
  return (
    <div className="about">
      <img className="portrait" src="/art/portrait.webp" width="72" height="90" alt="A pixel-art skeleton in a black hooded robe with a lantern on a staff, and a raven beside him, in a dead forest under a full moon." />
      <div>
        <p className="lead">{about.intro}</p>
        {about.text.map((t) => <p key={t}>{t}</p>)}
        <dl className="facts">
          {about.facts.map((f) => <div key={f.label}><dt>{f.label}</dt><dd>{f.value}</dd></div>)}
        </dl>
      </div>
    </div>
  )
}
