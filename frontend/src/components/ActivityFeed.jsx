export default function ActivityFeed({ events }) {
  if (!events?.length) return null
  return (
    <div className="mt-4 space-y-2">
      {events.map((e, idx) => (
        <div key={idx} className="bg-gray-50 border rounded p-2">
          <div className="text-xs text-gray-500">Step {e.step}</div>
          <div className="text-sm">{e.message}</div>
          {e.tool_call && (
            <pre className="text-xs mt-1 overflow-auto">{JSON.stringify(e.tool_call, null, 2)}</pre>
          )}
        </div>
      ))}
    </div>
  )
}