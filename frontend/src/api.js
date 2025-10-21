export async function runAgent(prompt) {
  const resp = await fetch("http://localhost:8000/api/run", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt })
  });
  if (!resp.ok) throw new Error("API error");
  return await resp.json();
}