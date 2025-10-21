import { useState } from 'react'

export default function PromptForm({ onRun, loading }) {
  const [text, setText] = useState("")
  return (
    <form
      className="flex gap-2"
      onSubmit={e => { e.preventDefault(); if (!text.trim()) return; onRun(text); }}
    >
      <input
        className="border rounded px-3 py-2 flex-1"
        placeholder="e.g., Find LLM agent patterns and summarize into 3 bullets"
        value={text}
        onChange={e => setText(e.target.value)}
      />
      <button className="px-4 py-2 rounded bg-black text-white" disabled={loading}>
        {loading ? 'Running…' : 'Run'}
      </button>
    </form>
  )
}