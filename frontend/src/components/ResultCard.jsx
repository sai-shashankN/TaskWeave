export default function ResultCard({ title, children }) {
  return (
    <div className="border rounded p-3">
      <h3 className="font-semibold mb-2">{title}</h3>
      <div>{children}</div>
    </div>
  )
}