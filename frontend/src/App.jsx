import { useState } from 'react'
import Header from './components/Header'
import PromptForm from './components/PromptForm'
import ActivityFeed from './components/ActivityFeed'
import TraceView from './components/TraceView'
import { runAgent } from './api'

export default function App() {
  const [events, setEvents] = useState([])
  const [answer, setAnswer] = useState("")
  const [loading, setLoading] = useState(false)

  async function onRun(prompt) {
    setLoading(true)
    setEvents([])
    setAnswer("")
    try {
      const res = await runAgent(prompt)
      setEvents(res.events || [])
      setAnswer(res.final_answer || "")
    } catch (e) {
      setEvents([{ step: 0, message: String(e) }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-3xl mx-auto p-4">
      <Header />
      <PromptForm onRun={onRun} loading={loading} />
      <ActivityFeed events={events} />
      <TraceView text={answer} />
    </div>
  )
}