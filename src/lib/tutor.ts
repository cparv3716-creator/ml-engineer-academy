export async function askTutor(
  message: string,
  signal: AbortSignal,
): Promise<string> {
  const url = process.env.NEXT_PUBLIC_TUTOR_API_URL;
  if (!url)
    throw new Error(
      "The AI tutor is not connected yet. Your prompt has not been sent. Configure the tutor adapter to enable responses.",
    );
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
    signal,
  });
  if (!res.ok)
    throw new Error(
      `Tutor unavailable (HTTP ${res.status}). Please try again later.`,
    );
  const result = await res.json();
  if (typeof result.answer !== "string")
    throw new Error("The tutor returned an invalid response.");
  return result.answer;
}
