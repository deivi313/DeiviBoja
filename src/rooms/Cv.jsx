import { education, experience, me, projects } from '../data/content.js'

export default function Cv() {
  return (
    <div className="sheet">
      <div className="sheet-head">
        <div>
          <h3>{me.name}</h3>
          <p>{me.role}, {me.place}</p>
        </div>
        <div className="row">
          <a className="btn" href={me.cv} download>Download CV</a>
          <a className="btn dark" href={me.cv} target="_blank" rel="noreferrer">Open PDF<span className="sr-only"> (opens in a new tab)</span></a>
        </div>
      </div>
      <section>
        <h4>Profile</h4>
        <p>Full-stack developer with a degree in Information and Communication Technology. I build complete web applications with React, Next.js, Node.js and MySQL, from the database design to the finished screen.</p>
      </section>
      <section>
        <h4>Projects</h4>
        <ul>{projects.map((p) => <li key={p.id}><strong>{p.name}</strong><br />{p.summary}</li>)}</ul>
      </section>
      <section>
        <h4>Work</h4>
        <ul>{experience.map((e) => <li key={e.role}><strong>{e.role}</strong><br />{e.company}, {e.when}</li>)}</ul>
      </section>
      <section>
        <h4>Education</h4>
        <ul>{education.map((e) => <li key={e.title}><strong>{e.title}</strong><br />{e.school}</li>)}</ul>
      </section>
    </div>
  )
}
