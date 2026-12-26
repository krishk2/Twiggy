import { useCallback, useState } from "react"
import { request } from "./api"

export function useTools(token: string) {
  const [busy, setBusy] = useState(false)
  const [notice, setNotice] = useState("")
  const [last, setLast] = useState("")
  const call = useCallback(async <T,>(name: string, data = {}) => {
    setBusy(true)
    setNotice("")
    try {
      const value = await request<T>("tools/" + name, token, data)
      setLast(name.replaceAll("_", " "))
      return value
    } catch (e) {
      setNotice(String(e))
    } finally {
      setBusy(false)
    }
  }, [token])
  return { call, busy, notice, last }
}
export type Call = ReturnType<typeof useTools>["call"]
