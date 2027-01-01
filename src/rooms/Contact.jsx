import { useState } from 'react'
import { me } from '../data/content.js'

export default function Contact() {
  const [note, setNote] = useState('')
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(me.email)
      setNote('Email address copied.')
    } catch {
      setNote('Your browser blocked copying. Select the address above and copy it.')
    }
  }
  return (
    <div className="contact">
      <p className="lead">Have a role, a project or a question? Email is the fastest way to reach me.</p>
      <p className="address">{me.email}</p>
      <div className="row">
        <a className="btn" href={`mailto:${me.email}`}>Write an email</a>
        <button type="button" className="btn quiet" onClick={copy}>Copy address</button>
      </div>
      <p className="note" role="status">{note}</p>
      <ul className="elsewhere">
        <li><a href={me.linkedin} target="_blank" rel="noreferrer">LinkedIn<span className="sr-only"> (opens in a new tab)</span></a></li>
        <li><a href={me.github} target="_blank" rel="noreferrer">GitHub<span className="sr-only"> (opens in a new tab)</span></a></li>
      </ul>
    </div>
  )
}
