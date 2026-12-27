import { useEffect, useState } from "react"
import { stream } from "./stream"

export function Delivery({ token, id }: { token: string; id: string }) {
  const [stage, setStage] = useState("PLACED")
  useEffect(() => {
    const controller = new AbortController()
    stream<string>("orders/" + id + "/events", token, setStage, undefined, controller.signal)
      .catch(() => {
        if (!controller.signal.aborted) setStage("Open Orders for updates")
      })
    return () => controller.abort()
  }, [id, token])
  return <p aria-live="polite">Delivery · {stage.replaceAll("_", " ")}</p>
}
