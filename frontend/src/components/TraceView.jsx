export default function TraceView({ text }) {
  if (!text) return null
  return (
    <div className="mt-4">
      <h3 className="font-semibold mb-1">Final Answer</h3>
      <div className="border rounded p-3 whitespace-pre-wrap text-sm">{text}</div>
    </div>
  )
}