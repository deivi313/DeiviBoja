import { skills } from '../data/content.js'

export default function Skills() {
  return (
    <dl className="skills">
      {skills.map(({ group, items }) => (
        <div key={group}>
          <dt>{group}</dt>
          <dd><ul className="chips">{items.map((s) => <li key={s}>{s}</li>)}</ul></dd>
        </div>
      ))}
    </dl>
  )
}
