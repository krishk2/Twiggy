/// <reference types="vite/client" />

const origin = (import.meta.env.VITE_API_ORIGIN || "").replace(/\/$/, "")
export const apiRoot = origin + "/api/"
