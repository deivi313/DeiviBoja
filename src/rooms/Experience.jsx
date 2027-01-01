import { education, experience } from '../data/content.js'

export default function Experience() {
  return (
    <div className="stack">
      <section>
        <h3>Work</h3>
        {experience.map((job) => (
          <article key={job.role + job.company} className="job">
            <div>
              <h4>{job.role}</h4>
              <p className="soft">{job.company}</p>
              <p className="soft">{job.when}</p>
            </div>
            <ul className="points">{job.points.map((p) => <li key={p}>{p}</li>)}</ul>
          </article>
        ))}
      </section>
      <section>
        <h3>Education</h3>
        <ul className="schools">
          {education.map((e) => <li key={e.title}><h4>{e.title}</h4><p className="soft">{e.school}</p></li>)}
        </ul>
      </section>
    </div>
  )
}
